from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI
from mn_wifi.link import wmediumd
from mn_wifi.wmediumdConnector import interference


def topology():

    net = Mininet_wifi(controller=Controller,
                       link=wmediumd,
                       wmediumd_mode=interference)

    info("*** Creating nodes\n")

    # Wireless stations
    sta1 = net.addStation('sta1', ip='10.0.0.1/8',
                          position='10,30,0')

    sta2 = net.addStation('sta2', ip='10.0.0.2/8',
                          position='20,40,0')

    # Primary Access Point
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='primary-ap',
        mode='g',
        channel='1',
        position='30,30,0'
    )

    # Backup Access Point
    ap2 = net.addAccessPoint(
        'ap2',
        ssid='backup-ap',
        mode='g',
        channel='6',
        position='60,30,0'
    )

    # SDN Switch
    s1 = net.addSwitch('s1')

    # Controller
    c0 = net.addController('c0')

    info("*** Configuring WiFi nodes\n")
    net.configureWifiNodes()

    net.plotGraph(max_x=100, max_y=100)

    info("*** Creating links\n")

    # APs connected to switch
    net.addLink(ap1, s1)
    net.addLink(ap2, s1)

    info("*** Starting network\n")

    net.build()

    c0.start()

    ap1.start([c0])
    ap2.start([c0])

    s1.start([c0])

    info("*** Running CLI\n")
    CLI(net)

    info("*** Stopping network\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()