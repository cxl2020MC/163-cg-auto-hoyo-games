import asyncio

from rapidocr import RapidOCR

# from rapidocr.main import RapidOCROutput
from rapidocr.utils.output import RapidOCROutput

from . import config, types
from .log import logger as log

engine = RapidOCR()

_image_path = config.SCREENSHOT_PATH


async def ocr_image_old(
    image_path: str | bytes = str(_image_path),
) -> RapidOCROutput | None:
    result = await asyncio.to_thread(engine, image_path)
    print(result)
    await asyncio.to_thread(
        result.vis, str(config.get_img_file_path("vis_det_rec.jpg"))
    )
    if isinstance(result, RapidOCROutput):
        return result
    return None


async def ocr_image(image_path: str | bytes = str(_image_path)) -> types.OCR_Results:
    result = await asyncio.to_thread(engine, image_path)
    log.debug(result)
    await asyncio.to_thread(
        result.vis, str(config.get_img_file_path("vis_det_rec.jpg"))
    )
    if isinstance(result, RapidOCROutput):
        result = to_ocr_result(result)
        log.debug(result)
        if result is None:
            log.warning("OCR 识别结果为空")
            return []
        else:
            return result
    else:
        log.error("OCR 识别失败: 返回数据类型错误")
        return []


def to_ocr_result(result: RapidOCROutput) -> types.OCR_Results | None:
    if not result.txts or result.boxes is None or not result.scores:
        return None
    return [types.OCR_Result(*x) for x in zip(result.txts, result.boxes, result.scores)]
