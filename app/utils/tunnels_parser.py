
import csv
from io import StringIO

# 原始数据
data = """address;country;countrycode;name;password;clients;maxclients;official;latitude;longitude;version;distance
149.28.164.124:50001;Australia;AU;CnCNet Australia;0;0;250;2;0;0;3;0
149.28.164.124:50000;Australia;AU;CnCNet Australia;0;4;250;2;0;0;2;0
49.13.152.109:50001;Germany;DE;CnCNet Europe;0;2;250;2;0;0;3;0"""

# 完整的解析 + 序列化类


class TunnelServerList:
    """隧道服务器列表管理器 - 支持解析和序列化"""

    FIELD_NAMES = [
        'address', 'country', 'countrycode', 'name', 'password',
        'clients', 'maxclients', 'official', 'latitude', 'longitude', 'version', 'distance'
    ]

    FIELD_TYPES = {
        'clients': int,
        'maxclients': int,
        'official': int,
        'latitude': float,
        'longitude': float,
        'version': int,
        'distance': int
    }

    def __init__(self):
        self.servers = []

    def parse(self, data_str):
        """从字符串解析服务器列表"""
        self.servers = []
        reader = csv.DictReader(
            StringIO(data_str), delimiter=';', fieldnames=self.FIELD_NAMES)
        next(reader)  # 跳过标题行

        for row in reader:
            server = {}
            for field in self.FIELD_NAMES:
                value = row.get(field, '')
                if field in self.FIELD_TYPES:
                    try:
                        value = self.FIELD_TYPES[field](value) if value else 0
                    except:
                        value = 0
                server[field] = value
            self.servers.append(server)
        return self

    def to_string(self, include_header=True):
        """将服务器列表转换回原格式字符串"""
        lines = []

        # 添加标题行
        if include_header:
            lines.append(';'.join(self.FIELD_NAMES))

        # 添加数据行
        for server in self.servers:
            values = []
            for field in self.FIELD_NAMES:
                val = server.get(field, '')
                values.append(str(val))
            lines.append(';'.join(values))

        return '\n'.join(lines)

    def add_server(self, server_dict):
        """添加服务器记录"""
        # 确保所有字段存在
        new_server = {}
        for field in self.FIELD_NAMES:
            value = server_dict.get(
                field, 0 if field in self.FIELD_TYPES else '')
            if field in self.FIELD_TYPES and not isinstance(value, (int, float)):
                try:
                    value = self.FIELD_TYPES[field](value)
                except:
                    value = 0
            new_server[field] = value
        self.servers.append(new_server)

    def filter_by_country_list(self, country_list):
        """按国家列表筛选"""
        return [s for s in self.servers if s['country'] in country_list]

    def filter_by_country(self, country):
        """按国家筛选"""
        return self.filter_by_country_list([country])

    def get_stats(self):
        """获取统计信息"""
        total = len(self.servers)
        total_clients = sum(s['clients'] for s in self.servers)
        total_capacity = sum(s['maxclients'] for s in self.servers)
        countries = len(set(s['country'] for s in self.servers))
        return {
            'total_servers': total,
            'total_clients': total_clients,
            'total_capacity': total_capacity,
            'available_slots': total_capacity - total_clients,
            'unique_countries': countries
        }
