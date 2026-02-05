class BadgeAdmin(ModelView, model=Badge):
    column_list = [Badge.name]
    name = "勋章"
    name_plural = "勋章管理"
    icon = "fa-solid fa-certificate"

class AnnouncementAdmin(ModelView, model=Announcement):
    column_list = [Announcement.type, Announcement.updateTime]
    name = "公告"
    name_plural = "公告管理"
    icon = "fa-solid fa-bullhorn"
