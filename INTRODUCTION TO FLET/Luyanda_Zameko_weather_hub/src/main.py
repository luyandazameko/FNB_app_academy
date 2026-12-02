import threading

import flet as ft

from models import City, WeatherReport
from services import CityStore, WeatherError, WeatherService

#Design tokens
BG = "#0F172A"
CARD = "#1E293B"
ACCENT = "#38BDF8"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
ERROR = "#F87171"


def card(content: ft.Control, padding: int = 16, **kw) -> ft.Container:
    return ft.Container(content=content, bgcolor=CARD, border_radius=16, padding=padding, **kw)


class WeatherApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.service = WeatherService()
        self.store = CityStore()
        self.report: WeatherReport | None = None
        self.error: str | None = None
        self.loading = False

        page.title = "Weather Hub"
        page.bgcolor = BG
        page.padding = 0
        page.theme_mode = ft.ThemeMode.DARK
        page.window.width = 420
        page.window.height = 780

        self.body = ft.Container(expand=True, padding=20)
        self.nav = ft.NavigationBar(
            bgcolor=CARD, indicator_color=ACCENT, selected_index=0,
            on_change=lambda e: self.show_view(e.control.selected_index),
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.WB_SUNNY_OUTLINED, selected_icon=ft.Icons.WB_SUNNY, label="Today"),
                ft.NavigationBarDestination(icon=ft.Icons.CALENDAR_MONTH_OUTLINED, selected_icon=ft.Icons.CALENDAR_MONTH, label="Forecast"),
                ft.NavigationBarDestination(icon=ft.Icons.LOCATION_CITY_OUTLINED, selected_icon=ft.Icons.LOCATION_CITY, label="Cities"),
            ],
        )
        page.navigation_bar = self.nav
        page.add(ft.SafeArea(self.body, expand=True))

        self.view_index = 0
        self.search_field = ft.TextField(
            hint_text="Search for a city…", border_radius=12, bgcolor=CARD, border_color=CARD,
            focused_border_color=ACCENT, expand=True, on_submit=self.on_search,
        )
        self.search_results: list[City] = []
        self.search_msg = ""

        self.show_view(0)
        self.refresh()

    #data
    def refresh(self, e=None):
        """Fetch fresh data in a background thread so the UI stays responsive."""
        if self.loading:
            return
        self.loading = True
        self.error = None
        self.render()
        threading.Thread(target=self._fetch, daemon=True).start()

    def _fetch(self):
        try:
            self.report = self.service.get_report(self.store.selected)
        except WeatherError as err:
            self.error = str(err)
        except Exception:  # last-resort guard so the app never crashes
            self.error = "Something went wrong. Please try again."
        finally:
            self.loading = False
            self.render()

    def on_search(self, e=None):
        q = self.search_field.value.strip()
        if not q:
            return
        try:
            self.search_results = self.service.search_cities(q)
            self.search_msg = "" if self.search_results else f"No cities found for “{q}”."
        except WeatherError as err:
            self.search_results, self.search_msg = [], str(err)
        self.render()

    def choose_city(self, city: City):
        self.store.select(city)
        self.show_view(0)
        self.refresh()

    #navigation / rendering
    def show_view(self, index: int):
        self.view_index = index
        self.nav.selected_index = index
        self.render()

    def render(self):
        views = [self.today_view, self.forecast_view, self.cities_view]
        self.body.content = views[self.view_index]()
        self.page.update()

    def header(self, title: str) -> ft.Row:
        return ft.Row(
            [
                ft.Column([
                    ft.Text(title, size=26, weight=ft.FontWeight.BOLD, color=TEXT),
                    ft.Text(self.store.selected.label, size=13, color=MUTED),
                ], spacing=0, expand=True),
                ft.IconButton(ft.Icons.REFRESH, icon_color=ACCENT, tooltip="Refresh",
                              on_click=self.refresh, disabled=self.loading),
            ],
        )

    def error_banner(self) -> ft.Control:
        return card(
            ft.Row([
                ft.Icon(ft.Icons.WIFI_OFF, color=ERROR),
                ft.Text(self.error, color=TEXT, expand=True),
                ft.TextButton("Retry", on_click=self.refresh),
            ]),
            border=ft.border.all(1, ERROR),
        )

    def status(self) -> ft.Control | None:
        if self.loading:
            return ft.Container(ft.ProgressRing(color=ACCENT), alignment=ft.Alignment.CENTER if hasattr(ft, "Alignment") else ft.alignment.center, padding=40)
        if self.error:
            return self.error_banner()
        return None

    #views
    def today_view(self) -> ft.Control:
        controls: list[ft.Control] = [self.header("Today")]
        s = self.status()
        if s is not None:
            controls.append(s)
        if self.report and not self.loading:
            r, c = self.report, self.report.current
            hero = ft.Container(
                content=ft.Column([
                    ft.Text(c.emoji, size=64),
                    ft.Text(f"{c.temperature:.0f}°C", size=56, weight=ft.FontWeight.BOLD, color=TEXT),
                    ft.Text(c.description, size=18, color=TEXT),
                    ft.Text(f"Feels like {c.feels_like:.0f}°C", size=13, color="#E0F2FE"),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                gradient=ft.LinearGradient(
                    begin=ft.Alignment(-1, -1), end=ft.Alignment(1, 1),
                    colors=["#0EA5E9", "#6366F1"] if c.is_day else ["#1E1B4B", "#312E81"],
                ),
                border_radius=24, padding=28, alignment=ft.Alignment(0, 0),
            )
            stats = ft.Row([
                self.stat_tile(ft.Icons.WATER_DROP, "Humidity", f"{c.humidity}%"),
                self.stat_tile(ft.Icons.AIR, "Wind", f"{c.wind_speed:.0f} km/h"),
                self.stat_tile(ft.Icons.UMBRELLA, "Rain", f"{r.forecast[0].rain_chance}%" if r.forecast else "–"),
            ], spacing=10)
            controls += [hero, stats, ft.Text(f"Updated {r.fetched_at}", size=12, color=MUTED, text_align=ft.TextAlign.CENTER)]
        return ft.Column(controls, spacing=16, scroll=ft.ScrollMode.AUTO)

    def stat_tile(self, icon, label, value) -> ft.Control:
        return card(
            ft.Column([
                ft.Icon(icon, color=ACCENT, size=22),
                ft.Text(value, weight=ft.FontWeight.BOLD, color=TEXT),
                ft.Text(label, size=11, color=MUTED),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
            padding=12, expand=True,
        )

    def forecast_view(self) -> ft.Control:
        controls: list[ft.Control] = [self.header("7-Day Forecast")]
        s = self.status()
        if s is not None:
            controls.append(s)
        if self.report and not self.loading:
            for d in self.report.forecast:
                controls.append(card(ft.Row([
                    ft.Text(d.emoji, size=28),
                    ft.Column([
                        ft.Text(d.weekday, weight=ft.FontWeight.W_600, color=TEXT),
                        ft.Text(d.description, size=12, color=MUTED),
                    ], spacing=0, expand=True),
                    ft.Text(f"💧{d.rain_chance}%", size=12, color=ACCENT),
                    ft.Text(f"{d.temp_max:.0f}° / {d.temp_min:.0f}°", color=TEXT, weight=ft.FontWeight.BOLD),
                ], spacing=12), padding=12))
        return ft.Column(controls, spacing=10, scroll=ft.ScrollMode.AUTO)

    def cities_view(self) -> ft.Control:
        controls: list[ft.Control] = [
            ft.Text("Cities", size=26, weight=ft.FontWeight.BOLD, color=TEXT),
            ft.Row([self.search_field, ft.IconButton(ft.Icons.SEARCH, icon_color=ACCENT, on_click=self.on_search)]),
        ]
        if self.search_msg:
            controls.append(ft.Text(self.search_msg, color=ERROR))
        for c in self.search_results:
            controls.append(card(ft.Row([
                ft.Text(c.label, color=TEXT, expand=True),
                ft.IconButton(ft.Icons.BOOKMARK_ADD_OUTLINED, icon_color=ACCENT, tooltip="Save city",
                              on_click=lambda e, c=c: self.save_city(c)),
                ft.IconButton(ft.Icons.ARROW_FORWARD, icon_color=ACCENT, tooltip="View weather",
                              on_click=lambda e, c=c: self.choose_city(c)),
            ]), padding=8))
        controls.append(ft.Text("Saved cities", size=16, weight=ft.FontWeight.W_600, color=MUTED))
        if not self.store.saved:
            controls.append(ft.Text("No saved cities yet. Search and save one above.", color=MUTED))
        for c in self.store.saved:
            controls.append(card(ft.Row([
                ft.Icon(ft.Icons.PLACE, color=ACCENT),
                ft.Text(c.label, color=TEXT, expand=True),
                ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color=ERROR, tooltip="Remove",
                              on_click=lambda e, c=c: self.delete_city(c)),
                ft.IconButton(ft.Icons.ARROW_FORWARD, icon_color=ACCENT, tooltip="View weather",
                              on_click=lambda e, c=c: self.choose_city(c)),
            ]), padding=8))
        return ft.Column(controls, spacing=10, scroll=ft.ScrollMode.AUTO)

    def save_city(self, city: City):
        self.store.add(city)
        self.render()

    def delete_city(self, city: City):
        self.store.remove(city)
        self.render()


def main(page: ft.Page):
    WeatherApp(page)


if __name__ == "__main__":
    ft.run(main) if hasattr(ft, "run") else ft.app(target=main)
