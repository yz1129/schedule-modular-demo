"""
程序入口：模块调用测试
"""
from schedule_service import add_schedule


if __name__ == "__main__":
    print("===== 日程新增模块测试 =====")
    # 测试用例1：合法日程
    ok, msg, s = add_schedule(
        title="网络安全实验",
        content="提交实验报告",
        start_time="14:00",
        end_time="16:00"
    )
    print(msg, s)

    # 测试用例2：非法（标题为空）
    ok2, msg2, s2 = add_schedule("", "随便备注", "09:00", "10:00")
    print(msg2)
