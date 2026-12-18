from PIL import Image, ImageEnhance, ImageOps


def apply_grayscale(image: Image.Image) -> Image.Image:
    """Переводит изображение в оттенки серого, сохраняя альфа-канал при наличии."""
    if image.mode == "RGBA":
        r, g, b, alpha = image.split()
        gray = ImageOps.grayscale(Image.merge("RGB", (r, g, b)))
        return Image.merge("RGBA", (gray, gray, gray, alpha))
    return ImageOps.grayscale(image)


def apply_brightness(image: Image.Image, factor: float = 1.0) -> Image.Image:
    """Регулирует яркость изображения (1.0 — без изменений, <1.0 — темнее, >1.0 — светлее)."""
    if factor < 0:
        raise ValueError("Коэффициент яркости не может быть отрицательным.")
    if factor == 1.0:
        return image.copy()

    enhancer = ImageEnhance.Brightness(image)
    return enhancer.enhance(factor)


def apply_basic_filters(
    image: Image.Image,
    grayscale: bool = False,
    brightness: float = 1.0,
) -> Image.Image:
    """Последовательно применяет базовые фильтры 1-го релиза."""
    result = image.copy()
    if grayscale:
        result = apply_grayscale(result)
    if brightness != 1.0:
        result = apply_brightness(result, brightness)
    return result
