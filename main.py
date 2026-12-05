from weather import get_weather_vars
import flet as ft
import asyncio

def mainp(page: ft.Page):
    weather_data = get_weather_vars("Бугульма")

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
    else:
        # Заглушки на случай, если wttr.in при старте не ответил
        city = "Бугульма"
        now_weather = "Нет связи с сервером"
        now_temp = "—"
        now_feels_like = "—"
        now_humidity = "—"
        now_pressure = "—"
        now_wind_speed = "—"
        now_wind_angle = "—"
        warnings = "Попробуйте обновить через 30 сек"
        tom_date = "—"
        tom_weather = "—"
        tom_temp_min = "—"
        tom_temp_max_str = "—"
        tom_feels_like = "—"
        tom_wind_speed = "—"
        tom_wind_angle = "—"

    page.title = ("BugulmaWeatherAPP")
    page.theme_mode = ft.ThemeMode.DARK

    #TAB1 CONTENT TODAY CONTENT
    todayopov = ft.Text("Today:", weight=ft.FontWeight.BOLD, italic=True, size = 24)

    temp_label = ft.Text(value=f"Temperature: {now_temp}", margin=ft.Margin.only(), weight=ft.FontWeight.BOLD)

    feelslike_label =  ft.Text(value=f"Temperature feels like: {now_feels_like}", margin=ft.Margin.only(), weight=ft.FontWeight.BOLD)

    wind_label = ft.Text(value=f"Wind Speed: {now_wind_speed}, Angle: {now_wind_angle}", margin=ft.Margin.only(), weight=ft.FontWeight.BOLD)

    weather_label = ft.Text(value=f"Weather: {now_weather}", margin=ft.Margin.only(),weight=ft.FontWeight.BOLD)

    humidity_label = ft.Text(value=f"Humidity: {now_humidity}", margin=ft.Margin.only(), weight=ft.FontWeight.BOLD)

    pressure_label = ft.Text(value=f"Pressure: {now_pressure}", margin=ft.Margin.only(), weight=ft.FontWeight.BOLD)

    warns = ft.Text(value=f"Warnings: {warnings}", margin=ft.Margin.only(), weight=ft.FontWeight.BOLD)





    #TAB2 CONTENT TODAY CONTENT
    tomopov2 = ft.Text(f"Tomorrow, {tom_date}", weight=ft.FontWeight.BOLD, italic=True, size = 24)

    temp_label2 = ft.Text(value=f"Tomorrow min temperature: {tom_temp_min}", margin=ft.Margin.only(), weight=ft.FontWeight.BOLD)

    tempmax_label2 = ft.Text(value=f"Tomorrow max temperature: {tom_temp_max_str}", margin=ft.Margin.only(),weight=ft.FontWeight.BOLD)

    tempfeel_label2 = ft.Text(value=f"Tomorrow feels like temperature: {tom_feels_like}", margin=ft.Margin.only(),weight=ft.FontWeight.BOLD)

    wind_label2 = ft.Text(value=f"Tomorrow wind speed: {tom_wind_speed}, Angle: {tom_wind_angle}", margin=ft.Margin.only(),weight=ft.FontWeight.BOLD)

    weather_label2 = ft.Text(value=f"Tomorrow weather: {tom_weather}", margin=ft.Margin.only(),weight=ft.FontWeight.BOLD)

    def themechanger(e):
        if e.control.value == "Dark":
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    #TAB 3 CONTENT
    theme_label = ft.Text("Choose a theme")

    theme_dropdown = ft.Dropdown(label="Choose a theme what you want white/dark",
                                 options=[ft.dropdown.Option("Dark"), ft.dropdown.Option("White")],
                                 on_select=themechanger,
    )







    def change1tab(e):
        column1.visible=True
        column2.visible=False
        row3.visible = False

        page.update()

    def change2tab(e):
        column1.visible=False
        column2.visible=True
        row3.visible = False
        page.update()

    def change3tab(e):
        column1.visible=False
        column2.visible=False
        row3.visible=True
        page.update()

    def updateweather():
        page.update()
        page.controls.clear()
        mainp(page)


    async def update30sec():
        while True:
            await asyncio.sleep(30)
            updateweather()

    ring = ft.ProgressRing(width=20, height=20, visible=True)

    page.add(ring)


    tab1 = ft.Button(
        content="Today",
        on_click=change1tab
    )

    tab2 = ft.Button(
        content="Tomorrow",
        on_click=change2tab
    )

    tab3 = ft.Button(
        content="Settings",
        on_click=change3tab
    )

    column1 = ft.Column([todayopov, temp_label, feelslike_label, wind_label, weather_label, humidity_label, pressure_label, warns], visible=True)

    column2 = ft.Column([tomopov2, temp_label2, tempmax_label2, tempfeel_label2, wind_label2, weather_label2], visible=False)

    row3 = ft.Column([theme_label, theme_dropdown],visible=False)




    page.add(
        ft.Row([tab1, tab2, tab3])
    )

    page.add(
        column1, column2, row3
    )

    page.add(
        ft.Text("BugulmaWeatherAPP", weight=ft.FontWeight.BOLD, margin=ft.Margin.only(left=60, top=65), size=24)
    )


    page.run_task(update30sec)
ft.run(mainp)