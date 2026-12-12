class Deivce:
    count=0
    def __init__(self,ip,mac,name):
        self.ip=ip
        self.mac_address=mac
        self.name=name
        Deivce.count+=1


class Tv(Deivce):
    def turn_on(self):
        pass
    def turn_on(self):
        pass

class Thermo(Deivce):
    def get_degree(self):
        
        