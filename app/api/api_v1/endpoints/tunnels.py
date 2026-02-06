from fastapi import APIRouter
from app.utils.tunnels_parser import TunnelServerList
from fastapi.responses import PlainTextResponse
import requests

router = APIRouter()


@router.get("/all", response_class=PlainTextResponse)
def all():
    data = requests.get("https://cncnet.org/master-list").text
    return data


@router.get("/cn", response_class=PlainTextResponse)
def cn():
    tunnel_list = TunnelServerList()
    data = requests.get("https://cncnet.org/master-list").text
    tunnel_list.parse(data)
    tunnel_list.servers = tunnel_list.filter_by_country("China")
    return tunnel_list.to_string()


@router.get("/zh", response_class=PlainTextResponse)
def zh():
    tunnel_list = TunnelServerList()
    data = requests.get("https://cncnet.org/master-list").text
    tunnel_list.parse(data)
    tunnel_list.servers = tunnel_list.filter_by_country_list(
        ['China', 'Hong Kong', 'Macao', 'Macau'])
    return tunnel_list.to_string()


@router.get("/official", response_class=PlainTextResponse)
def official():
    return "address;country;countrycode;name;password;clients;maxclients;official;latitude;longitude;version;distance 120.211.70.69:50000;China;CN;[CN][官方]Dreamcloud Private Server;0;0;200;2;0;0;2;0"
