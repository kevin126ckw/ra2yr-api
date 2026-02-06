from fastapi import APIRouter
from app.utils.tunnels_parser import TunnelServerList
import requests

router = APIRouter()


@router.get("/all")
def all():
    data = requests.get("https://cncnet.org/master-list").text
    return data


@router.get("/cn")
def cn():
    tunnel_list = TunnelServerList()
    data = requests.get("https://cncnet.org/master-list").text
    tunnel_list.parse(data)
    tunnel_list.servers = tunnel_list.filter_by_country("China")
    return tunnel_list.to_string()


@router.get("/zh")
def zh():
    tunnel_list = TunnelServerList()
    data = requests.get("https://cncnet.org/master-list").text
    tunnel_list.parse(data)
    tunnel_list.servers = tunnel_list.filter_by_country_list(
        ['China', 'Hong Kong', 'Macao', 'Macau'])
    return tunnel_list.to_string()
