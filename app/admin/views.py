from sqladmin import ModelView
from wtforms import SelectField
from app.models.user import User, Badge
from app.models.component import Component
from app.models.question import QuestionBank
from app.models.updater import UpdaterServer, UpdaterInfo
from app.models.system import SystemConfig
from app.models.anno import Announcement
from app.models.thanks import Thanks
from app.models.system_ext import BanList, OnlineUser
from app.models.custom_map import CustomMap
import os

class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.username, User.email, User.role, User.side]
    name = "用户"
    name_plural = "用户管理"
    icon = "fa-solid fa-user"

class ComponentAdmin(ModelView, model=Component):
    column_list = [Component.id, Component.name, Component.type, Component.uploadUser]
    name = "组件"
    name_plural = "组件管理"
    icon = "fa-solid fa-cube"

class QuestionBankAdmin(ModelView, model=QuestionBank):
    column_list = [QuestionBank.id, QuestionBank.problem, QuestionBank.type]
    name = "题库"
    name_plural = "题库管理"
    icon = "fa-solid fa-question"

class UpdaterServerAdmin(ModelView, model=UpdaterServer):
    column_list = [UpdaterServer.name, UpdaterServer.url, UpdaterServer.priority]
    name = "更新服务器"
    name_plural = "更新节点"
    icon = "fa-solid fa-server"

class UpdaterInfoAdmin(ModelView, model=UpdaterInfo):
    column_list = [UpdaterInfo.version, UpdaterInfo.channel, UpdaterInfo.updateTime]
    name = "版本信息"
    name_plural = "版本发布"
    icon = "fa-solid fa-code-branch"
    form_overrides = dict(channel=SelectField)
    form_args = dict(channel=dict(choices=[("stable", "Stable"), ("insiders", "Insiders")]))

class SystemConfigAdmin(ModelView, model=SystemConfig):
    column_list = [SystemConfig.section, SystemConfig.key, SystemConfig.value]
    name = "系统配置"
    name_plural = "配置字典"
    icon = "fa-solid fa-gear"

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

class ThanksAdmin(ModelView, model=Thanks):
    column_list = [Thanks.content, Thanks.author, Thanks.priority]
    name = "致谢"
    name_plural = "致谢管理"
    icon = "fa-solid fa-heart"

class BanListAdmin(ModelView, model=BanList):
    column_list = [BanList.mac, BanList.reason, BanList.expire_time]
    name = "封禁"
    name_plural = "封禁名单"
    icon = "fa-solid fa-ban"

class OnlineUserAdmin(ModelView, model=OnlineUser):
    column_list = [OnlineUser.username, OnlineUser.mac, OnlineUser.login_time]
    name = "在线"
    name_plural = "在线玩家"
    icon = "fa-solid fa-users-viewfinder"
    can_create = False
    can_edit = False

class CustomMapAdmin(ModelView, model=CustomMap):
    column_list = [CustomMap.sha1, CustomMap.file_name, CustomMap.game_id, CustomMap.file_size, CustomMap.upload_time]
    name = "地图"
    name_plural = "地图管理"
    icon = "fa-solid fa-map"
    column_searchable_list = [CustomMap.sha1, CustomMap.file_name, CustomMap.game_id]
    column_sortable_list = [CustomMap.upload_time, CustomMap.file_size]

    async def on_model_delete(self, model: CustomMap, request) -> None:
        if model.file_path and os.path.exists(model.file_path):
            try:
                os.remove(model.file_path)
            except Exception as e:
                # Log error or pass
                pass
