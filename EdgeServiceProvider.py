import EdgeServer
from EndDevice import EndDevice


class EdgeServiceProvider:
    def __init__(self,edge_servers,end_device):
        self.edge_servers = EdgeServer.edge_servers
        self.end_device = EndDevice.end_device

        #return response - page 3 model, like cost,pi_i

    def SRA(self):
        pass

    def SUM(self):
        pass

    def MUMS(self):
        pass

    def edge_server_delay(self):
        pass

    def edge_server_noise(self):
        pass

