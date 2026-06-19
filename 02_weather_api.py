"""
练习脚本 2：用 requests 发 GET 请求获取天气 API 的 JSON 数据
使用免费天气 API：wttr.in（无需注册，无需 API Key）
"""
import requests


def get_weather(city="Beijing"):
    """查询指定城市的天气信息"""
    url = f"https://wttr.in/{city}?format=j1"

    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()  # 非 200 状态码则抛异常
        data = resp.json()

        # 提取关键信息
        current = data["current_condition"][0]
        weather_desc = current["weatherDesc"][0]["value"]
        temp_c = current["temp_C"]
        humidity = current["humidity"]
        wind_speed = current["windspeedKmph"]

        print("=" * 50)
        print(f"[City]    {city}")
        print(f"[Weather] {weather_desc}")
        print(f"[Temp]    {temp_c}C")
        print(f"[Humidity]{humidity}%")
        print(f"[Wind]    {wind_speed} km/h")
        print("=" * 50)

        return data

    except requests.exceptions.RequestException as e:
        print(f"请求失败：{e}")
        return None


if __name__ == "__main__":
    # 查北京天气，也可换成 Shanghai / Chengdu 等
    get_weather("Rizhao")
