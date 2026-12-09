import asyncio
from collections.abc import Coroutine
from typing import Any

from playwright.async_api import Locator, Page, expect

from .log import logger as log


async def check_login(page: Page):
    log.debug("检查登录")
    # login_status = await page.get_by_text("登录").is_visible()
    try:
        await expect(page.get_by_text("登录")).to_be_visible()
        login_status = True
    except AssertionError:
        login_status = False

    log.info(f"登录状态: {login_status}")
    return login_status


async def auto_login(page: Page, phone, password):
    # await page.get_by_role("banner").get_by_text("登录").dispatch_event('click')
    await page.get_by_placeholder("手机号").fill(phone)
    await page.get_by_text("密码登录").first.dispatch_event("click")
    await page.get_by_placeholder("密码").fill(password)
    await page.get_by_role("button", name="登录").click()
    # await page.get_by_role("link", name="同意").click()
    await page.get_by_text("同意", exact=True).click()
    await page.get_by_role("button", name="登录").click()
    log.info("登录成功, 等待10秒")
    await page.wait_for_timeout(10000)


def get_launch_game_url(game_code: str):
    return f"https://cg.163.com/?action_link=cloudgaming%3A%2F%2Fstartgame%3Fgame_code%3D{game_code}%26game_open_action%3Dthis_game"


async def launch_game(page: Page, game_code: str):
    await page.goto(get_launch_game_url(game_code))
    await check_login(page)
    # add_background_task(asyncio.create_task(check_cg_game_activity(page)))
    # add_background_task(asyncio.create_task(check_cg_game_home_activity(page)))
    # add_background_task(asyncio.create_task(check_cg_game_key_position(page)))
    # add_background_task(asyncio.create_task(
    #     select_cg_server_run_game_normal_mode(page)))
    # add_background_task(asyncio.create_task(agree_exit_cg_game(page)))
    # asyncio.create_task(check_cg_game_activity(page))
    # asyncio.create_task(check_cg_game_home_activity(page))
    # asyncio.create_task(check_cg_game_key_position(page))
    # asyncio.create_task(select_cg_server_run_game_normal_mode(page))
    # asyncio.create_task(agree_exit_cg_game(page))

    # add_background_task(check_cg_game_activity(page), "check_cg_game_activity")
    # add_background_task(check_cg_game_home_activity(page), "check_cg_game_home_activity")
    # add_background_task(check_cg_game_key_position(page), "check_cg_game_key_position")
    add_background_task(check_cg_game_activity_v2(page), "check_cg_game_activity_v2")
    add_background_task(
        check_cg_game_home_activity_v2(page), "check_cg_game_home_activity_v2"
    )
    add_background_task(
        check_cg_game_key_position_v2(page), "check_cg_game_key_position_v2"
    )
    add_background_task(
        select_cg_server_run_game_normal_mode(page),
        "select_cg_server_run_game_normal_mode",
    )
    add_background_task(agree_exit_cg_game(page), "agree_exit_cg_game")


async def click_locator(locator: Locator):
    # return await locator.click()
    return await locator.dispatch_event("click")


async def check_cg_game_activity(page: Page):
    log.debug("检查云游戏活动")

    locator = page.locator("div.gameactivity")
    try:
        await expect(locator).to_be_visible(timeout=50000)
        activity_status = True
    except AssertionError:
        activity_status = False

    log.info(f"云游戏活动页面: {activity_status}")
    if activity_status:
        log.info("发现云游戏活动，点击关闭")
        await (page.locator("iframe").first.content_frame.get_by_role("button")).click()

        # await page.evaluate('() => document.querySelector(".gameactivity").remove()')

    return activity_status


async def check_cg_game_activity_v2(page: Page):
    log.debug("检查云游戏活动")
    locator = page.locator("div.gameactivity")
    try:
        await expect(locator).to_be_visible(timeout=50000)
        activity_status = True
    except AssertionError:
        activity_status = False

    log.info(f"云游戏活动页面: {activity_status}")
    if activity_status:
        log.info("发现云游戏活动，尝试关闭")
        await page.evaluate('() => document.querySelector("div.gameactivity").remove()')
    return activity_status


async def check_cg_game_home_activity(page: Page):
    log.debug("检查云游戏主页活动")
    # <button data-v-437e421d="" class="slide-close"></button>
    # div.slide
    locator = page.locator("div.slide")
    try:
        await expect(locator).to_be_visible()
        home_activity_status = True
    except AssertionError:
        home_activity_status = False

    log.info(f"云游戏主页活动页面: {home_activity_status}")
    if home_activity_status:
        log.info("发现云游戏主页活动，点击关闭")
        locator = page.locator("div.slide button.slide-close")
        # await locator.click()
        # await locator.dispatch_event('click')
        await click_locator(locator)

    return home_activity_status


async def check_cg_game_home_activity_v2(page: Page):
    log.debug("检查云游戏主页活动")
    # <button data-v-437e421d="" class="slide-close"></button>
    # div.slide
    # #app > div.slide.confirm-shade.popup.landscape
    locator = page.locator("div.slide.confirm-shade")
    try:
        await expect(locator).to_be_visible()
        home_activity_status = True
    except AssertionError:
        home_activity_status = False

    log.info(f"云游戏主页活动页面: {home_activity_status}")
    if home_activity_status:
        log.info("发现云游戏主页活动，尝试关闭")
        await page.evaluate(
            '() => document.querySelector("div.slide.confirm-shade").remove()'
        )

    return home_activity_status


async def check_cg_game_key_position(page: Page):
    log.debug("检查云游戏按键位置")
    locator = page.locator("div.keylayout")
    try:
        await expect(locator).to_be_visible(timeout=50000)
        key_position_status = True
    except AssertionError:
        key_position_status = False

    log.info(f"云游戏按键位置页面: {key_position_status}")
    if key_position_status:
        log.info("发现云游戏按键位置页面，尝试关闭")
        await locator.press("F12")

    return key_position_status


async def check_cg_game_key_position_v2(page: Page):
    log.debug("检查云游戏按键位置")
    locator = page.locator("div.keylayout")
    try:
        await expect(locator).to_be_visible(timeout=50000)
        key_position_status = True
    except AssertionError:
        key_position_status = False

    log.info(f"云游戏按键位置页面: {key_position_status}")
    if key_position_status:
        log.info("发现云游戏按键位置页面，尝试关闭")
        await page.evaluate('() => document.querySelector("div.keylayout").remove()')

    return key_position_status


async def select_cg_server_run_game_normal_mode(page: Page):
    try:
        await expect(page.get_by_text("请选择服务器")).to_be_visible()
        normal_mode_status = True
    except AssertionError:
        normal_mode_status = False
    log.info(f"云游戏切换服务器页面: {normal_mode_status}")
    if normal_mode_status:
        log.info("发现云游戏切换服务器页面，尝试点击进入游戏")
        await click_locator(page.locator(".serve_normal .icon.serve_select"))
        await click_locator(page.get_by_text("马上游玩"))


async def agree_exit_cg_game(page: Page):
    try:
        await expect(page.get_by_text("退出并开启新游戏")).to_be_visible()
        normal_mode_status = True
    except AssertionError:
        normal_mode_status = False
    log.info(f"云游戏退出并开启新游戏页面: {normal_mode_status}")
    if normal_mode_status:
        log.info("发现云游戏退出并开启新游戏页面，尝试点击确定退出")
        await page.get_by_text("确定退出").click()


async def exit_cg_game(page: Page):
    await page.locator("body").press("Escape")
    await page.get_by_text("退出游戏").click()
    await page.get_by_text("确认", exact=True).click()
    return True


background_task: set[asyncio.Task] = set()


def add_background_task(corn: Coroutine[Any, Any, Any], task_name: str | None = None):
    asyncio_task = asyncio.create_task(corn)
    if task_name:
        asyncio_task.set_name(task_name)
    log.info(
        f"添加后台任务: {asyncio_task.get_name()} ，当前后台任务数量: {len(background_task) + 1}"
    )

    def task_done_callback(t: asyncio.Task):
        background_task.discard(t)
        try:
            t.result()
        except Exception:  # noqa: BLE001
            log.exception(f"后台任务 {t.get_name()} 发生异常:")
        else:
            log.info(
                f"后台任务 {t.get_name()} 已完成，当前后台任务列表: {[t.get_name() for t in background_task]}"
            )

    asyncio_task.add_done_callback(task_done_callback)
    background_task.add(asyncio_task)
    log.debug(
        f"添加后台任务 {asyncio_task.get_name()} 已完成，当前后台任务列表: {[t.get_name() for t in background_task]}"
    )
