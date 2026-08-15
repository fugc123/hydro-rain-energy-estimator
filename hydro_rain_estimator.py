#!/usr/bin/env python3
import sys
import os
import json
import time
import math
import locale
from datetime import datetime, timedelta
import urllib.request
import urllib.parse
import urllib.error

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

def get_os_language():
    try:
        if sys.platform == "win32":
            import ctypes
            windll = ctypes.windll.kernel32
            user_lang = windll.GetUserDefaultUILanguage()
            primary_lang = user_lang & 0x3FF
            if primary_lang == 0x0A:
                return "es"
    except Exception:
        pass
    try:
        loc = locale.getdefaultlocale()[0]
        if loc and loc.lower().startswith("es"):
            return "es"
    except Exception:
        pass
    try:
        env_lang = os.environ.get("LANG", "") or os.environ.get("LC_ALL", "") or os.environ.get("LANGUAGE", "")
        if env_lang.lower().startswith("es"):
            return "es"
    except Exception:
        pass
    return "en"

LANG = get_os_language()

STRINGS = {
    "es": {
        "title": "ESTIMADOR DE ENERGÍA HIDROELÉCTRICA POR LLUVIA",
        "subtitle": "Impacto en Fábricas, Ciudades y Electrodomésticos",
        "menu_header": "🌊 SELECCIONA UNA DE LAS 10 REPRESAS MÁS IMPORTANTES:",
        "menu_exit": " [ 0] Salir del programa",
        "prompt_choice": "👉 Ingresa el número de la represa [1-10]: ",
        "invalid_choice": "⚠️  Opción no válida. Por favor ingresa un número entre 1 y 10.",
        "invalid_int": "⚠️  Por favor ingresa un número entero.",
        "date_header": "📅 INGRESO DE FECHA A CONSULTAR:",
        "date_hint_1": "   • Presiona [ENTER] para usar la fecha de ayer ({})",
        "date_hint_2": "   • O ingresa una fecha histórica en formato AAAA-MM-DD (ej: {})",
        "date_prompt": "👉 Fecha (AAAA-MM-DD) [{}]: ",
        "date_future": "⚠️  La fecha no puede ser futura. Ingresa hoy o una fecha pasada.",
        "date_old": "⚠️  Las APIs meteorológicas tienen datos a partir de 1960. Elige una fecha más reciente.",
        "date_invalid": "⚠️  Formato inválido. Debe ser exactamente AAAA-MM-DD (ejemplo: 2023-10-15).",
        "connecting": "⏳ Conectando con Open-Meteo para {} ({}, {}) en {}...",
        "api_error": "❌ Error al obtener datos de la API: {}",
        "api_retry_hint": "Puedes intentar con otra fecha o verificar tu conexión a Internet.",
        "dam_selected": "📍 REPRESA SELECCIONADA: {} ({})",
        "dam_details": "   🌊 Río: {} | Caída neta: {}m | Capacidad: {:,} MW",
        "date_analyzed": "   📅 Fecha analizada: {}",
        "precip_dry": "🌧️  PRECIPITACIÓN REGISTRADA: {:.2f} mm (Día Seco / Sin Lluvias Significativas)",
        "precip_dry_info": "ℹ️  Ese día no hubo precipitaciones directas registradas sobre la cuenca de la represa.",
        "precip_dry_note": "   (Las represas operan gracias al caudal acumulado de días previos en su embalse).",
        "intensity_light": "Llovizna leve",
        "intensity_mod": "Lluvia moderada",
        "intensity_heavy": "Lluvia intensa / Tormenta",
        "precip_recorded": "🌧️  PRECIPITACIÓN REGISTRADA: {:.2f} mm ({})",
        "vol_total": "💧  Volumen de agua caído en la cuenca: {} m³ de agua",
        "vol_eff": "🌊  Volumen efectivo aprovechable por turbinas: {} m³",
        "energy_header": "⚡ ENERGÍA HIDROELÉCTRICA ESTIMADA DE ESTA LLUVIA:",
        "fac_header": "🏭 IMPACTO EN EL SECTOR INDUSTRIAL / FÁBRICAS:",
        "fac_line1": "   • Equivalente a la energía para operar {} días de 1 fábrica industrial estándar.",
        "fac_line2": "   • O mantener {:,} fábricas e industrias produciendo a plena carga durante 24 horas continuas.",
        "city_header": "🏙️ IMPACTO EN CIUDADES Y VIVIENDAS:",
        "city_line1": "   • 🏠 Suministro eléctrico para {} hogares durante 1 mes completo (300 kWh/mes).",
        "city_line2": "   • 🏙️ Abastecimiento total para una ciudad de 100,000 habitantes durante {:.1f} días seguidos.",
        "city_line3": "   • 🌐 Cubre el {:.2f}% del consumo diario de una gran metrópolis.",
        "app_header": "⚡ EQUIVALENCIAS EN ELECTRODOMÉSTICOS Y DISPOSITIVOS:",
        "app_line1": "   • 🧊 Refrigerador / Heladera: {} años continuos funcionando sin parar.",
        "app_line2": "   • 🚗 Autos Eléctricos (EV 60 kWh): {} recargas completas (~400 km c/u).",
        "app_line3": "   • 📺 Smart TVs 4K encendidas: {} horas de streaming.",
        "app_line4": "   • 📱 Cargas de Smartphones: {} recargas al 100%.",
        "dry_tip": "💡 Nota: Elige otra fecha (por ejemplo una fecha con tormenta) para visualizar el desglose completo de equivalencias energéticas.",
        "api_footer": "📡 Datos meteorológicos obtenidos en tiempo real de Open-Meteo API (Open Access)",
        "prompt_continue": "¿Deseas consultar otra represa o fecha? (S/N): ",
        "exit_msg": "\n👋 ¡Hasta pronto! Cuidemos el agua y la energía.\n",
        "interrupted": "\n\nPrograma interrumpido por el usuario. Saliendo...\n",
        "units_billion": "Mil Millones",
        "units_million": "Millones",
        "head_label": "Caída",
        "cap_label": "Capacidad",
        "river_label": "Río"
    },
    "en": {
        "title": "HYDROELECTRIC RAIN ENERGY ESTIMATOR",
        "subtitle": "Estimated Impact on Factories, Cities & Appliances",
        "menu_header": "🌊 SELECT ONE OF THE TOP 10 HYDROELECTRIC DAMS:",
        "menu_exit": " [ 0] Exit program",
        "prompt_choice": "👉 Enter the dam number [1-10]: ",
        "invalid_choice": "⚠️  Invalid option. Please enter a number between 1 and 10.",
        "invalid_int": "⚠️  Please enter an integer number.",
        "date_header": "📅 ENTER DATE TO QUERY:",
        "date_hint_1": "   • Press [ENTER] to use yesterday's date ({})",
        "date_hint_2": "   • Or enter a historical date in YYYY-MM-DD format (e.g.: {})",
        "date_prompt": "👉 Date (YYYY-MM-DD) [{}]: ",
        "date_future": "⚠️  Date cannot be in the future. Please enter today or a past date.",
        "date_old": "⚠️  Weather APIs hold data starting from 1960. Please choose a more recent date.",
        "date_invalid": "⚠️  Invalid format. Must be exactly YYYY-MM-DD (e.g.: 2023-10-15).",
        "connecting": "⏳ Connecting to Open-Meteo for {} ({}, {}) on {}...",
        "api_error": "❌ Error fetching weather data from API: {}",
        "api_retry_hint": "You can try another date or check your Internet connection.",
        "dam_selected": "📍 SELECTED DAM: {} ({})",
        "dam_details": "   🌊 River: {} | Net Head: {}m | Capacity: {:,} MW",
        "date_analyzed": "   📅 Analyzed Date: {}",
        "precip_dry": "🌧️  RECORDED PRECIPITATION: {:.2f} mm (Dry Day / No Significant Rainfall)",
        "precip_dry_info": "ℹ️  No direct rainfall was recorded over the dam catchment area on this date.",
        "precip_dry_note": "   (Hydroelectric dams operate continuously from prior accumulated reservoir storage).",
        "intensity_light": "Light Drizzle",
        "intensity_mod": "Moderate Rain",
        "intensity_heavy": "Heavy Rain / Storm",
        "precip_recorded": "🌧️  RECORDED PRECIPITATION: {:.2f} mm ({})",
        "vol_total": "💧  Total rainfall volume over catchment: {} m³ of water",
        "vol_eff": "🌊  Effective runoff volume harnessed by turbines: {} m³",
        "energy_header": "⚡ ESTIMATED HYDROELECTRIC ENERGY FROM THIS RAINFALL:",
        "fac_header": "🏭 IMPACT ON INDUSTRIAL SECTOR / FACTORIES:",
        "fac_line1": "   • Equivalent to the energy required to run 1 standard manufacturing plant for {} days.",
        "fac_line2": "   • Or power {:,} industrial manufacturing plants running at full capacity for 24 hours.",
        "city_header": "🏙️ IMPACT ON CITIES AND HOUSEHOLDS:",
        "city_line1": "   • 🏠 Full electric power for {} households for 1 entire month (300 kWh/month).",
        "city_line2": "   • 🏙️ Complete supply for a city of 100,000 residents for {:.1f} consecutive days.",
        "city_line3": "   • 🌐 Covers {:.2f}% of the daily energy demand of a major megacity.",
        "app_header": "⚡ EQUIVALENCIES IN APPLIANCES & TECHNOLOGY:",
        "app_line1": "   • 🧊 Standard Refrigerator: {} continuous years of non-stop operation.",
        "app_line2": "   • 🚗 Electric Vehicles (60 kWh EV): {} full battery charges (~400 km range each).",
        "app_line3": "   • 📺 4K Smart TVs: {} hours of streaming playback.",
        "app_line4": "   • 📱 Smartphone Charges: {} recharges to 100%.",
        "dry_tip": "💡 Tip: Choose another date (e.g. during a storm) to view full energy conversion breakdown.",
        "api_footer": "📡 Real-time weather data provided by Open-Meteo Open Access Weather API",
        "prompt_continue": "Would you like to query another dam or date? (Y/N): ",
        "exit_msg": "\n👋 Goodbye! Let's conserve water and energy.\n",
        "interrupted": "\n\nProgram interrupted by user. Exiting...\n",
        "units_billion": "Billion",
        "units_million": "Million",
        "head_label": "Head",
        "cap_label": "Capacity",
        "river_label": "River"
    }
}

def t(key):
    return STRINGS.get(LANG, STRINGS["en"]).get(key, STRINGS["en"].get(key, key))

class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    CYAN = "\033[96m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    MAGENTA = "\033[95m"
    WHITE = "\033[97m"

def cprint(text, color=Colors.WHITE, bold=False, end="\n"):
    style = Colors.BOLD if bold else ""
    print(f"{style}{color}{text}{Colors.RESET}", end=end)

REPRESAS = [
    {
        "id": 1,
        "nombre_es": "Represa de Itaipú",
        "nombre_en": "Itaipu Dam",
        "paises_es": "Brasil 🇧🇷 / Paraguay 🇵🇾",
        "paises_en": "Brazil 🇧🇷 / Paraguay 🇵🇾",
        "rio_es": "Río Paraná",
        "rio_en": "Parana River",
        "lat": -25.4086,
        "lon": -54.5889,
        "caida_m": 118.0,
        "cuenca_km2": 820000.0,
        "cuenca_efectiva_km2": 13500.0,
        "capacidad_mw": 14000
    },
    {
        "id": 2,
        "nombre_es": "Represa de Yacyretá",
        "nombre_en": "Yacyreta Dam",
        "paises_es": "Argentina 🇦🇷 / Paraguay 🇵🇾",
        "paises_en": "Argentina 🇦🇷 / Paraguay 🇵🇾",
        "rio_es": "Río Paraná",
        "rio_en": "Parana River",
        "lat": -27.4828,
        "lon": -56.7381,
        "caida_m": 21.3,
        "cuenca_km2": 975000.0,
        "cuenca_efectiva_km2": 16000.0,
        "capacidad_mw": 3200
    },
    {
        "id": 3,
        "nombre_es": "Presa de las Tres Gargantas",
        "nombre_en": "Three Gorges Dam",
        "paises_es": "China 🇨🇳",
        "paises_en": "China 🇨🇳",
        "rio_es": "Río Yangtsé",
        "rio_en": "Yangtze River",
        "lat": 30.8239,
        "lon": 111.0033,
        "caida_m": 113.0,
        "cuenca_km2": 1000000.0,
        "cuenca_efectiva_km2": 25000.0,
        "capacidad_mw": 22500
    },
    {
        "id": 4,
        "nombre_es": "Central Hidroeléctrica Simón Bolívar (Guri)",
        "nombre_en": "Simon Bolivar / Guri Dam",
        "paises_es": "Venezuela 🇻🇪",
        "paises_en": "Venezuela 🇻🇪",
        "rio_es": "Río Caroní",
        "rio_en": "Caroni River",
        "lat": 7.7667,
        "lon": -62.9989,
        "caida_m": 130.0,
        "cuenca_km2": 95000.0,
        "cuenca_efectiva_km2": 4250.0,
        "capacidad_mw": 10235
    },
    {
        "id": 5,
        "nombre_es": "Represa de Belo Monte",
        "nombre_en": "Belo Monte Dam",
        "paises_es": "Brasil 🇧🇷",
        "paises_en": "Brazil 🇧🇷",
        "rio_es": "Río Xingú (Amazonas)",
        "rio_en": "Xingu River (Amazon)",
        "lat": -3.1239,
        "lon": -51.7744,
        "caida_m": 87.5,
        "cuenca_km2": 510000.0,
        "cuenca_efectiva_km2": 8500.0,
        "capacidad_mw": 11233
    },
    {
        "id": 6,
        "nombre_es": "Central Hidroeléctrica de Tucuruí",
        "nombre_en": "Tucurui Dam",
        "paises_es": "Brasil 🇧🇷",
        "paises_en": "Brazil 🇧🇷",
        "rio_es": "Río Tocantins",
        "rio_en": "Tocantins River",
        "lat": -3.8328,
        "lon": -49.6489,
        "caida_m": 72.0,
        "cuenca_km2": 758000.0,
        "cuenca_efectiva_km2": 9000.0,
        "capacidad_mw": 8370
    },
    {
        "id": 7,
        "nombre_es": "Presa Grand Coulee",
        "nombre_en": "Grand Coulee Dam",
        "paises_es": "Estados Unidos 🇺🇸",
        "paises_en": "United States 🇺🇸",
        "rio_es": "Río Columbia",
        "rio_en": "Columbia River",
        "lat": 47.9572,
        "lon": -118.9817,
        "caida_m": 116.0,
        "cuenca_km2": 192000.0,
        "cuenca_efectiva_km2": 6000.0,
        "capacidad_mw": 6809
    },
    {
        "id": 8,
        "nombre_es": "Sayano-Shushenskaya",
        "nombre_en": "Sayano-Shushenskaya Dam",
        "paises_es": "Rusia 🇷🇺",
        "paises_en": "Russia 🇷🇺",
        "rio_es": "Río Yeniséi",
        "rio_en": "Yenisei River",
        "lat": 52.8317,
        "lon": 91.3683,
        "caida_m": 194.0,
        "cuenca_km2": 180000.0,
        "cuenca_efectiva_km2": 5500.0,
        "capacidad_mw": 6400
    },
    {
        "id": 9,
        "nombre_es": "Presa Hoover",
        "nombre_en": "Hoover Dam",
        "paises_es": "Estados Unidos 🇺🇸",
        "paises_en": "United States 🇺🇸",
        "rio_es": "Río Colorado",
        "rio_en": "Colorado River",
        "lat": 36.0160,
        "lon": -114.7377,
        "caida_m": 180.0,
        "cuenca_km2": 640000.0,
        "cuenca_efectiva_km2": 4500.0,
        "capacidad_mw": 2080
    },
    {
        "id": 10,
        "nombre_es": "Represa de Salto Grande",
        "nombre_en": "Salto Grande Dam",
        "paises_es": "Argentina 🇦🇷 / Uruguay 🇺🇾",
        "paises_en": "Argentina 🇦🇷 / Uruguay 🇺🇾",
        "rio_es": "Río Uruguay",
        "rio_en": "Uruguay River",
        "lat": -31.2725,
        "lon": -57.9333,
        "caida_m": 25.3,
        "cuenca_km2": 244000.0,
        "cuenca_efectiva_km2": 5000.0,
        "capacidad_mw": 1890
    }
]

ASCII_WELCOME = r"""
___                        ___
    /     \                  /     \
   |  ###  |                |  ###  |
   | #@@@@# |    _______    | #@@@@# |
   |  ###  |    /       \   |  ###  |
    \     /    |    (o)    |   \     /
     ---       |           |    ---
               |   \___/   |
                \         /
                 ---------
"""

ASCII_DAM = r"""
                  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
                 ~  EMBALSE HIDROELÉCTRICO  ~
               ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
              |  ______   ______   ______   ______ |
              | |  ||  | |  ||  | |  ||  | |  ||  ||
              | |__||__| |__||__| |__||__| |__||__||
             /|                                    |\
            / |  [==]      [==]      [==]     [==] | \
           /  |   ||        ||        ||       ||  |  \
          /   |~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|   \
         /    |    TURBINAS / GENERADORES (⚡⚡⚡)   |    \
        /_____|____________________________________|_____\
              \      🌊🌊🌊 CAUDAL DE SALIDA 🌊🌊🌊     /
               \________________________________________/
"""

ASCII_FACTORY = r"""
                     ( )  ( )  ( )
                      )    )    )
                     (    (    (
                    |==| |==| |==|
                    |  | |  | |  |
                  __|__| |__| |__|__
                 /                  \
                /  PARQUE INDUSTRIAL \
               |   ================   |
               |  [|||]  [|||]  [|||] |
               |  [|||]  [|||]  [|||] |
               |______________________|
"""

ASCII_CITY = r"""
                 |    |               |
                 |    |   ___   |     |   |
             ____|____|__|   |__|_____|___|____
            |  []  []  [] | |   | []  []  []   |
            |  []  []  [] | |   | []  []  []   |
            |  []  []  [] | |   | []  []  []   |
            |  []  []  [] | |___| []  []  []   |
          __|_____________|_____|______________|__
         /  _  _  _  _  _  _  _  _  _  _  _  _    \
        /  CIUDADES Y HOGARES ABASTECIDOS (💡💡)   \
       /____________________________________________\
       |  🏠  [___]   🏡   [___]   🏠   [___]   🏡  |
       |____________________________________________|
"""

ASCII_APPLIANCES = r"""
      .----------------.   .----------------.   .----------------.
      |  REFRIGERATOR  |   | ELECTRIC CAR   |   | SMART TECH & TV|
      |   .--------.   |   |      ____      |   |   .--------.   |
      |   |  FREEZ |   |   |  ___/  | \_    |   |   | ⚡ 4K ⚡ |   |
      |   |--------|   |   | [__     _  \_  |   |   '--------'   |
      |   |  FOOD  |   |   |  (o)---(o)--'  |   |     )____(     |
      |   '--------'   |   |   [🔋 BATT]    |   |    [📱 100%]   |
      '----------------'   '----------------'   '----------------'
"""

ASCII_RAIN = r"""
                 .-~~~-.
         .- ~ ~-(       )_ _
        /                     ~ -.
       |    RAIN CLOUD / NUBE     \
        \                         /
         '-.______..___________.-'
            /  /  /  /  /  /  /
           /  /  /  /  /  /  /
          💧 💧 💧 💧 💧 💧 💧
"""

def fetch_precipitation_open_meteo(lat: float, lon: float, date_str: str):
    target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    today = datetime.utcnow().date()
    days_diff = (today - target_date).days

    if days_diff > 5:
        base_url = "https://archive-api.open-meteo.com/v1/archive"
    else:
        base_url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": f"{lat:.4f}",
        "longitude": f"{lon:.4f}",
        "start_date": date_str,
        "end_date": date_str,
        "daily": "precipitation_sum,rain_sum,temperature_2m_max",
        "timezone": "auto"
    }

    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    headers = {"User-Agent": "AntigravityHydroCli/1.0"}
    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            if response.status != 200:
                raise Exception(f"Error HTTP {response.status}")
            data = json.loads(response.read().decode("utf-8"))
            daily = data.get("daily", {})
            precip_list = daily.get("precipitation_sum", [0.0])
            precip = precip_list[0] if precip_list and precip_list[0] is not None else 0.0
            temp_max_list = daily.get("temperature_2m_max", [None])
            temp_max = temp_max_list[0] if temp_max_list else None
            return {
                "success": True,
                "precipitation_mm": float(precip),
                "temp_max": temp_max,
                "source": "Open-Meteo Open Weather API",
                "url": url
            }
    except urllib.error.HTTPError as e:
        alt_base = "https://api.open-meteo.com/v1/forecast" if base_url != "https://api.open-meteo.com/v1/forecast" else "https://archive-api.open-meteo.com/v1/archive"
        alt_url = f"{alt_base}?{urllib.parse.urlencode(params)}"
        try:
            req_alt = urllib.request.Request(alt_url, headers=headers)
            with urllib.request.urlopen(req_alt, timeout=10) as response:
                data = json.loads(response.read().decode("utf-8"))
                daily = data.get("daily", {})
                precip = daily.get("precipitation_sum", [0.0])[0] or 0.0
                temp_max = daily.get("temperature_2m_max", [None])[0]
                return {
                    "success": True,
                    "precipitation_mm": float(precip),
                    "temp_max": temp_max,
                    "source": "Open-Meteo Backup API",
                    "url": alt_url
                }
        except Exception:
            return {
                "success": False,
                "error": f"HTTP Error: {e.code} - {e.reason}",
                "precipitation_mm": 0.0
            }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "precipitation_mm": 0.0
        }

def calculate_hydro_energy(represa: dict, precip_mm: float):
    rho = 1000.0
    g = 9.81
    eficiencia = 0.88
    c_escorrentia = 0.42

    area_efectiva_km2 = represa.get("cuenca_efectiva_km2", 10000.0)
    caida_m = represa.get("caida_m", 50.0)

    volumen_total_m3 = (precip_mm / 1000.0) * (area_efectiva_km2 * 1_000_000.0)
    volumen_efectivo_m3 = volumen_total_m3 * c_escorrentia
    energia_joules = volumen_efectivo_m3 * rho * g * caida_m * eficiencia

    energia_kwh = energia_joules / 3.6e6
    energia_mwh = energia_kwh / 1000.0
    energia_gwh = energia_mwh / 1000.0

    fabricas_dias = energia_kwh / 25000.0
    hogares_mes = energia_kwh / 300.0
    ciudad_100k_dias = energia_kwh / 400000.0
    porcentaje_megaciudad_dia = (energia_gwh / 50.0) * 100.0

    refrigerador_anios = (energia_kwh / 1.2) / 365.0
    autos_cargas_completas = energia_kwh / 60.0
    smart_tv_horas = energia_kwh / 0.1
    smartphones_cargas = energia_kwh / 0.015

    return {
        "precip_mm": precip_mm,
        "volumen_total_m3": volumen_total_m3,
        "volumen_efectivo_m3": volumen_efectivo_m3,
        "energia_kwh": energia_kwh,
        "energia_mwh": energia_mwh,
        "energia_gwh": energia_gwh,
        "fabricas_dias": fabricas_dias,
        "hogares_mes": hogares_mes,
        "ciudad_100k_dias": ciudad_100k_dias,
        "porcentaje_megaciudad_dia": porcentaje_megaciudad_dia,
        "refrigerador_anios": refrigerador_anios,
        "autos_cargas_completas": autos_cargas_completas,
        "smart_tv_horas": smart_tv_horas,
        "smartphones_cargas": smartphones_cargas
    }

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def print_banner():
    cprint(ASCII_WELCOME, color=Colors.CYAN, bold=True)
    cprint("╔══════════════════════════════════════════════════════════════════════╗", color=Colors.BLUE, bold=True)
    title_str = f"⚡ {t('title')} ⚡"
    cprint(f"║ {title_str:^68} ║", color=Colors.WHITE, bold=True)
    subtitle_str = t("subtitle")
    cprint(f"║ {subtitle_str:^68} ║", color=Colors.CYAN)
    cprint("╚══════════════════════════════════════════════════════════════════════╝", color=Colors.BLUE, bold=True)
    print()

def show_dams_menu():
    cprint(t("menu_header"), color=Colors.YELLOW, bold=True)
    print("-" * 72)
    for rep in REPRESAS:
        name = rep["nombre_es"] if LANG == "es" else rep["nombre_en"]
        country = rep["paises_es"] if LANG == "es" else rep["paises_en"]
        river = rep["rio_es"] if LANG == "es" else rep["rio_en"]
        cprint(f" [{rep['id']:2d}] {name:<38} | {country}", color=Colors.WHITE, bold=True)
        cprint(f"      📍 {river} • {t('head_label')}: {rep['caida_m']}m • {t('cap_label')}: {rep['capacidad_mw']:,} MW", color=Colors.DIM)
    print("-" * 72)
    cprint(t("menu_exit"), color=Colors.RED)
    print()

def get_user_dam_choice():
    while True:
        try:
            choice = input(f"{Colors.BOLD}{Colors.GREEN}{t('prompt_choice')}{Colors.RESET}").strip()
            if choice == "0":
                return None
            num = int(choice)
            if 1 <= num <= len(REPRESAS):
                return REPRESAS[num - 1]
            else:
                cprint(t("invalid_choice"), color=Colors.RED)
        except ValueError:
            cprint(t("invalid_int"), color=Colors.RED)

def get_user_date():
    yesterday = (datetime.utcnow() - timedelta(days=1)).strftime("%Y-%m-%d")
    sample_rain_date = "2023-11-03"
    
    print()
    cprint(t("date_header"), color=Colors.YELLOW, bold=True)
    cprint(t("date_hint_1").format(yesterday), color=Colors.CYAN)
    cprint(t("date_hint_2").format(sample_rain_date), color=Colors.DIM)
    
    while True:
        raw_date = input(f"{Colors.BOLD}{Colors.GREEN}{t('date_prompt').format(yesterday)}{Colors.RESET}").strip()
        if not raw_date:
            return yesterday
        try:
            parsed = datetime.strptime(raw_date, "%Y-%m-%d")
            if parsed.date() > datetime.utcnow().date():
                cprint(t("date_future"), color=Colors.RED)
                continue
            if parsed.year < 1960:
                cprint(t("date_old"), color=Colors.RED)
                continue
            return raw_date
        except ValueError:
            cprint(t("date_invalid"), color=Colors.RED)

def format_number(val: float, decimals: int = 1) -> str:
    billion_word = t("units_billion")
    million_word = t("units_million")
    if val >= 1_000_000_000:
        return f"{val/1_000_000_000:,.{decimals}f} {billion_word}"
    elif val >= 1_000_000:
        return f"{val/1_000_000:,.{decimals}f} {million_word}"
    elif val >= 1_000:
        return f"{val:,.{decimals}f}"
    else:
        return f"{val:.{decimals}f}"

def display_results(represa: dict, date_str: str, api_data: dict, results: dict):
    clear_screen()
    print_banner()

    name = represa["nombre_es"] if LANG == "es" else represa["nombre_en"]
    countries = represa["paises_es"] if LANG == "es" else represa["paises_en"]
    river = represa["rio_es"] if LANG == "es" else represa["rio_en"]

    cprint(t("dam_selected").format(name.upper(), countries), color=Colors.CYAN, bold=True)
    cprint(t("dam_details").format(river, represa['caida_m'], represa['capacidad_mw']), color=Colors.WHITE)
    cprint(t("date_analyzed").format(date_str), color=Colors.YELLOW, bold=True)
    print("=" * 72)

    precip = results["precip_mm"]

    cprint(ASCII_RAIN, color=Colors.CYAN)
    
    if precip == 0.0:
        cprint(t("precip_dry").format(precip), color=Colors.WHITE, bold=True)
        cprint(t("precip_dry_info"), color=Colors.YELLOW)
        cprint(t("precip_dry_note"), color=Colors.DIM)
        print()
    else:
        if precip < 5:
            intensity = t("intensity_light")
        elif precip < 25:
            intensity = t("intensity_mod")
        else:
            intensity = t("intensity_heavy")
        cprint(t("precip_recorded").format(precip, intensity), color=Colors.GREEN, bold=True)
        cprint(t("vol_total").format(format_number(results['volumen_total_m3'])), color=Colors.CYAN)
        cprint(t("vol_eff").format(format_number(results['volumen_efectivo_m3'])), color=Colors.CYAN)
        print()

    cprint(ASCII_DAM, color=Colors.BLUE, bold=True)
    cprint(t("energy_header"), color=Colors.YELLOW, bold=True)
    cprint(f"   ▶ {results['energia_kwh']:,.1f} kWh", color=Colors.WHITE, bold=True)
    cprint(f"   ▶ {results['energia_mwh']:,.2f} MWh", color=Colors.GREEN, bold=True)
    cprint(f"   ▶ {results['energia_gwh']:,.4f} GWh", color=Colors.CYAN, bold=True)
    print("=" * 72)

    if precip > 0.0:
        cprint(ASCII_FACTORY, color=Colors.YELLOW, bold=True)
        cprint(t("fac_header"), color=Colors.YELLOW, bold=True)
        fab_count = math.ceil(results['fabricas_dias'])
        cprint(t("fac_line1").format(format_number(results['fabricas_dias'], 1)), color=Colors.WHITE)
        cprint(t("fac_line2").format(fab_count), color=Colors.GREEN, bold=True)
        print("-" * 72)

        cprint(ASCII_CITY, color=Colors.CYAN, bold=True)
        cprint(t("city_header"), color=Colors.CYAN, bold=True)
        cprint(t("city_line1").format(format_number(results['hogares_mes'], 0)), color=Colors.WHITE)
        cprint(t("city_line2").format(results['ciudad_100k_dias']), color=Colors.GREEN, bold=True)
        cprint(t("city_line3").format(results['porcentaje_megaciudad_dia']), color=Colors.CYAN)
        print("-" * 72)

        cprint(ASCII_APPLIANCES, color=Colors.MAGENTA, bold=True)
        cprint(t("app_header"), color=Colors.MAGENTA, bold=True)
        cprint(t("app_line1").format(format_number(results['refrigerador_anios'], 1)), color=Colors.WHITE)
        cprint(t("app_line2").format(format_number(results['autos_cargas_completas'], 0)), color=Colors.GREEN)
        cprint(t("app_line3").format(format_number(results['smart_tv_horas'], 0)), color=Colors.CYAN)
        cprint(t("app_line4").format(format_number(results['smartphones_cargas'], 0)), color=Colors.YELLOW)
        print("=" * 72)
    else:
        cprint(t("dry_tip"), color=Colors.YELLOW)

    print()
    cprint(t("api_footer"), color=Colors.DIM)
    print()

def main():
    while True:
        clear_screen()
        print_banner()
        show_dams_menu()

        dam = get_user_dam_choice()
        if not dam:
            cprint(t("exit_msg"), color=Colors.CYAN, bold=True)
            break

        date_str = get_user_date()

        dam_name = dam["nombre_es"] if LANG == "es" else dam["nombre_en"]
        print()
        cprint(t("connecting").format(dam_name, dam["lat"], dam["lon"], date_str), color=Colors.YELLOW)
        time.sleep(0.6)

        weather_res = fetch_precipitation_open_meteo(dam["lat"], dam["lon"], date_str)

        if not weather_res.get("success"):
            cprint(t("api_error").format(weather_res.get('error', 'Unknown')), color=Colors.RED, bold=True)
            cprint(t("api_retry_hint"), color=Colors.YELLOW)
        else:
            precip = weather_res["precipitation_mm"]
            results = calculate_hydro_energy(dam, precip)
            display_results(dam, date_str, weather_res, results)

        cprint(t("prompt_continue"), color=Colors.GREEN, bold=True, end="")
        continuar = input().strip().lower()
        if LANG == "es":
            if continuar not in ["s", "si", "y", "yes", ""]:
                cprint(t("exit_msg"), color=Colors.CYAN, bold=True)
                break
        else:
            if continuar not in ["y", "yes", "s", "si", ""]:
                cprint(t("exit_msg"), color=Colors.CYAN, bold=True)
                break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}{t('interrupted')}{Colors.RESET}\n")
