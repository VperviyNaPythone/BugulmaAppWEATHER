from weather import get_weather_vars
import flet as ft
import asyncio


def mainp(page: ft.Page):
    page.title = "BugulmaWeatherAPP"
    page.theme_mode = ft.ThemeMode.DARK

    todayopov = ft.Text("Today:", weight=ft.FontWeight.BOLD, italic=True, size=24)
    temp_label = ft.Text(value="Temperature: loading...", weight=ft.FontWeight.BOLD, size=16)
    feelslike_label = ft.Text(value="Temperature feels like: —", weight=ft.FontWeight.BOLD, size=16)
    wind_label = ft.Text(value="Wind Speed: —, Angle: —", weight=ft.FontWeight.BOLD, size=16)
    weather_label = ft.Text(value="Weather: —", weight=ft.FontWeight.BOLD, size=16)
    humidity_label = ft.Text(value="Humidity: —", weight=ft.FontWeight.BOLD, size=16)
    pressure_label = ft.Text(value="Pressure: —", weight=ft.FontWeight.BOLD, size=16)
    warns = ft.Text(value="Warnings: —", weight=ft.FontWeight.BOLD, size=16)

    tomopov2 = ft.Text("Tomorrow:", weight=ft.FontWeight.BOLD, italic=True, size=24)
    temp_label2 = ft.Text(value="Tomorrow min temperature: —", weight=ft.FontWeight.BOLD, size=16)
    tempmax_label2 = ft.Text(value="Tomorrow max temperature: —", weight=ft.FontWeight.BOLD, size=16)
    tempfeel_label2 = ft.Text(value="Tomorrow feels like temperature: —", weight=ft.FontWeight.BOLD, size=16)
    wind_label2 = ft.Text(value="Tomorrow wind speed: —, Angle: —", weight=ft.FontWeight.BOLD, size=16)
    weather_label2 = ft.Text(value="Tomorrow weather: —", weight=ft.FontWeight.BOLD, size=16)

    def themechanger(e):
        if e.control.value == "Dark":
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    theme_label = ft.Text("Choose a theme", size=18, weight=ft.FontWeight.BOLD)
    theme_dropdown = ft.Dropdown(
        label="Choose a theme white/dark",
        value="Dark",
        options=[ft.dropdown.Option("Dark"), ft.dropdown.Option("White")],
        on_select=themechanger,
        expand=True,
    )

    def on_nav_change(e):
        idx = e.control.selected_index
        column1.visible = idx == 0
        column2.visible = idx == 1
        row3.visible = idx == 2
        page.update()

    page.navigation_bar = ft.NavigationBar(
        selected_index=0,
        on_change=on_nav_change,
        indicator_color=ft.Colors.BLUE_700,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.WB_SUNNY_OUTLINED, selected_icon=ft.Icons.WB_SUNNY, label="Today"),
            ft.NavigationBarDestination(icon=ft.Icons.CALENDAR_TODAY_OUTLINED, selected_icon=ft.Icons.CALENDAR_TODAY, label="Tomorrow"),
            ft.NavigationBarDestination(icon=ft.Icons.SETTINGS_OUTLINED, selected_icon=ft.Icons.SETTINGS, label="Settings"),
        ],
    )

    async def updateweather():
        ring.visible = True
        page.update()

        weather_data = await asyncio.to_thread(get_weather_vars, "Бугульма")
        if weather_data:
            (
                city,
                now_weather,
                now_temp,
                now_feels_like,
                now_humidity,
                now_pressure,
                now_wind_speed,
                now_wind_angle,
                warnings,
                tom_date,
                tom_weather,
                tom_temp_min,
                tom_temp_max_str,
                tom_feels_like,
                tom_wind_speed,
                tom_wind_angle,
            ) = weather_data

            temp_label.value = f"Temperature: {now_temp}"
            feelslike_label.value = f"Temperature feels like: {now_feels_like}"
            wind_label.value = f"Wind Speed: {now_wind_speed}, Angle: {now_wind_angle}"
            weather_label.value = f"Weather: {now_weather}"
            humidity_label.value = f"Humidity: {now_humidity}"
            pressure_label.value = f"Pressure: {now_pressure}"
            warns.value = f"Warnings: {warnings}"

            tomopov2.value = f"Tomorrow, {tom_date}"
            temp_label2.value = f"Tomorrow min temperature: {tom_temp_min}"
            tempmax_label2.value = f"Tomorrow max temperature: {tom_temp_max_str}"
            tempfeel_label2.value = f"Tomorrow feels like temperature: {tom_feels_like}"
            wind_label2.value = f"Tomorrow wind speed: {tom_wind_speed}, Angle: {tom_wind_angle}"
            weather_label2.value = f"Tomorrow weather: {tom_weather}"

        ring.visible = False
        page.update()

    async def update30sec():
        while True:
            await updateweather()
            await asyncio.sleep(30)

    ring = ft.ProgressRing(width=20, height=20, visible=False)

    column1 = ft.Column(
        [todayopov, temp_label, feelslike_label, wind_label, weather_label, humidity_label, pressure_label, warns],
        visible=True,
        spacing=12,
    )
    column2 = ft.Column(
        [tomopov2, temp_label2, tempmax_label2, tempfeel_label2, wind_label2, weather_label2],
        visible=False,
        spacing=12,
    )
    row3 = ft.Column([theme_label, theme_dropdown], visible=False, spacing=12)

    page.add(
        ft.SafeArea(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.Row([ft.Text("BugulmaWeatherAPP", weight=ft.FontWeight.BOLD, size=24), ring], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Divider(),
                        column1,
                        column2,
                        row3,
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    spacing=14,
                ),
                padding=16,
                expand=True,
            ),
            expand=True,
        )
    )

    page.run_task(update30sec)


if __name__ == "__main__":
    ft.run(mainp)


