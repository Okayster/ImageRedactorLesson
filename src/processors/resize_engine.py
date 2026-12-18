from PIL import Image


def calculate_proportional_size(
    orig_width: int,
    orig_height: int,
    target_width: int | None = None,
    target_height: int | None = None,
) -> tuple[int, int]:
    """Пересчитывает ширину или высоту с сохранением исходных пропорций."""
    if orig_width <= 0 or orig_height <= 0:
        raise ValueError("Исходные размеры изображения должны быть больше нуля.")

    aspect_ratio = orig_width / orig_height

    if target_width and not target_height:
        new_height = max(1, round(target_width / aspect_ratio))
        return target_width, new_height

    if target_height and not target_width:
        new_width = max(1, round(target_height * aspect_ratio))
        return new_width, target_height

    if target_width and target_height:
        new_height = max(1, round(target_width / aspect_ratio))
        return target_width, new_height

    return orig_width, orig_height


def resize_image(
    image: Image.Image,
    width: int | None = None,
    height: int | None = None,
    keep_aspect: bool = True,
) -> Image.Image:
    """Изменяет размер изображения с использованием фильтра LANCZOS."""
    orig_w, orig_h = image.size

    if keep_aspect:
        new_w, new_h = calculate_proportional_size(orig_w, orig_h, width, height)
    else:
        new_w = width if width and width > 0 else orig_w
        new_h = height if height and height > 0 else orig_h

    if (new_w, new_h) == (orig_w, orig_h):
        return image.copy()

    return image.resize((new_w, new_h), Image.Resampling.LANCZOS)
