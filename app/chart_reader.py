from PIL import Image
import cv2
import numpy as np


def read_chart_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return "Unable to read chart image."

    height, width, channels = image.shape

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(gray, 50, 150)

    edge_density = np.sum(edges > 0) / (height * width)

    left_side = gray[:, :width // 2]
    right_side = gray[:, width // 2:]

    left_brightness = np.mean(left_side)
    right_brightness = np.mean(right_side)

    if right_brightness > left_brightness:
        visual_bias = "possible bullish movement or stronger activity on the right side of the chart"
    elif right_brightness < left_brightness:
        visual_bias = "possible bearish movement or weaker price activity on the right side of the chart"
    else:
        visual_bias = "neutral or ranging visual structure"

    if edge_density > 0.12:
        volatility = "high volatility / many candles or chart details"
    elif edge_density > 0.06:
        volatility = "medium volatility"
    else:
        volatility = "low volatility or clean chart structure"

    observation = f"""
Chart Image Observations:
- Image size: {width}x{height}
- Visual bias: {visual_bias}
- Volatility estimate: {volatility}
- Edge density score: {round(float(edge_density), 4)}

Price Action Areas To Analyze:
- Trend direction
- Market structure
- Support and resistance
- Breakouts
- Pullbacks
- Rejections
- Liquidity sweeps
- Buy or sell bias
"""

    return observation