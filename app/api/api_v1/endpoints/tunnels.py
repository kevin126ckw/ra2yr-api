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
    raw_list = TunnelServerList()
    data = requests.get("https://cncnet.org/master-list").text
    raw_list.parse(data)
    official_server = None
    for s in raw_list.servers:
        if "Dreamcloud" in s['address']:
            official_server = s
            break
    if not official_server:
        official_server = {
            'address': '120.211.70.69:50000',
            'country': 'China',
            'countrycode': 'CN',
            'name': '[CN][官方]Dreamcloud Private Server',
            'password': '0',
            'clients': 0,
            'maxclients': 200,
            'official': 2,
            'latitude': 0,
            'longitude': 0,
            'version': 2,
            'distance': 0
        }
    tunnel_list = TunnelServerList()
    tunnel_list.add_server({
        'address': '120.211.70.69:50000',
        'country': 'China',
        'countrycode': 'CN',
        'name': '[CN][官方]Dreamcloud Private Server',
        'password': '0',
        'clients': official_server['clients'],
        'maxclients': official_server['maxclients'],
        'official': 2,
        'latitude': 0,
        'longitude': 0,
        'version': official_server['version'],
        'distance': 0
    })
    # tunnel_list.add_server(official_server)
    # tunnel_list.add_server(official_server)
    return tunnel_list.to_string()
