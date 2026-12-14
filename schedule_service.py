"""
日程业务模块
提供新增日程、校验日程信息的接口
"""
from schedule_model import Schedule


def add_schedule(title: str, content: str, start_time: str, end_time: str) -> tuple[bool, str, Schedule | None]:
    """
    新增日程接口
    :param title: 日程标题
    :param content: 日程备注内容
    :param start_time: 开始时间
    :param end_time: 结束时间
    :return: (是否成功, 提示信息, 日程对象)
    """
    # 数据校验
    if not title.strip():
        return False, "标题不能为空", None
    if not start_time.strip() or not end_time.strip():
        return False, "起止时间不能为空", None

    # 创建日程对象
    new_schedule = Schedule(title, content, start_time, end_time)
    return True, "新增日程成功", new_schedule
