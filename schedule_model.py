"""
日程实体模块
定义日程实体，封装日程数据
"""

class Schedule:
    def __init__(self, title: str, content: str, start_time: str, end_time: str, is_finished: bool = False):
        self.title = title
        self.content = content
        self.start_time = start_time
        self.end_time = end_time
        self.is_finished = is_finished

    def __repr__(self):
        return f"Schedule(title={self.title}, start={self.start_time}, end={self.end_time})"
