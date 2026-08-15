# ⚡ Hydroelectric Rain Energy Estimator (CLI)

An interactive terminal-based Python tool that queries historical or real-time precipitation for the world's Top 10 hydroelectric dams via the **Open-Meteo Open Weather API**, computes theoretical & practical hydroelectric output, and visualizes the energy equivalencies in factories, cities, and household appliances with rich ASCII art.

```text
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
```

---

## 🌐 Automatic Language Detection (English & Spanish)

The script automatically detects your Operating System's language (Windows UI language, `locale`, or environment variables).
- If your system is set to **Spanish**, the interface displays entirely in **Español**.
- For any other system language, it displays entirely in **English**.

---

## 🚀 How to Run

Navigate to the project directory and run:

```bash
python hydro_rain_estimator.py
```

> **Zero Dependencies:** Built exclusively using Python's standard library (`urllib`, `json`, `datetime`, `math`, `locale`). No `pip install` required!

---

## 🌊 Top 10 Hydroelectric Dams Included

1. **Itaipu Dam** (Brazil 🇧🇷 / Paraguay 🇵🇾) - 14,000 MW (Paraná River)
2. **Yacyretá Dam** (Argentina 🇦🇷 / Paraguay 🇵🇾) - 3,200 MW (Paraná River)
3. **Three Gorges Dam** (China 🇨🇳) - 22,500 MW (Yangtze River)
4. **Simón Bolívar / Guri Dam** (Venezuela 🇻🇪) - 10,235 MW (Caroní River)
5. **Belo Monte Dam** (Brazil 🇧🇷) - 11,233 MW (Xingu River)
6. **Tucuruí Dam** (Brazil 🇧🇷) - 8,370 MW (Tocantins River)
7. **Grand Coulee Dam** (United States 🇺🇸) - 6,809 MW (Columbia River)
8. **Sayano-Shushenskaya** (Russia 🇷🇺) - 6,400 MW (Yenisei River)
9. **Hoover Dam** (United States 🇺🇸) - 2,080 MW (Colorado River)
10. **Salto Grande Dam** (Argentina 🇦🇷 / Uruguay 🇺🇾) - 1,890 MW (Uruguay River)

---

## 📊 Physics & Hydrological Calculation Model

1. **Precipitation Volume ($m^3$):**
   $$V_{\text{total}} = \frac{\text{Precipitation (mm)}}{1000} \times \text{Effective Catchment Area } (m^2)$$

2. **Useful Runoff Water Volume:**
   $$V_{\text{effective}} = V_{\text{total}} \times C_{\text{runoff}} \quad (C \approx 0.42)$$

3. **Potential Hydroelectric Energy ($Joules$):**
   $$E = \rho \cdot g \cdot V_{\text{effective}} \cdot H \cdot \eta$$
   - $\rho = 1000\text{ kg/m}^3$ (water density)
   - $g = 9.81\text{ m/s}^2$ (gravitational acceleration)
   - $H$: Net hydraulic head in meters
   - $\eta \approx 0.88$ (turbine & generator system efficiency)

4. **Kilowatt-Hours Conversion (kWh):**
   $$E_{\text{kWh}} = \frac{E_{\text{Joules}}}{3,600,000}$$

---

## 🏭 Visual Equivalencies & ASCII Graphics

- 🏭 **Industrial Plants / Factories:** Daily power supply for industrial manufacturing plants (~25,000 kWh/day).
- 🏙️ **Cities & Homes:** Total days powering an entire city of 100,000 residents or monthly consumption for families (300 kWh/month).
- ⚡ **Appliances & Technology:**
  - Continuous running years of Class A Refrigerators (1.2 kWh/day).
  - Full charges for 60 kWh Electric Vehicles (Tesla EV ~400 km range each).
  - Hours of 4K Smart TV playback (100W).
  - Full recharges of smartphones (15 Wh).

---

## 🧪 Great Test Dates with Notable Storms

Try these dates when prompted by the script to see large hydroelectric outputs:

| Dam | Date (YYYY-MM-DD) | Event / Description |
| :--- | :---: | :--- |
| **Itaipu Dam** | `2023-11-03` | Severe rainfall storm in Paraná Basin (~58 mm) |
| **Three Gorges** | `2020-07-18` | Major Yangtze River summer flood event (~62 mm) |
| **Guri Dam** | `2022-08-25` | Tropical rainy season downpour in Caroní (~45 mm) |
| **Yacyretá** | `2023-11-02` | Heavy subtropical rain over Corrientes/Misiones (~50 mm) |
| **Grand Coulee**| `2022-05-18` | Spring runoff & precipitation event (~18 mm) |
