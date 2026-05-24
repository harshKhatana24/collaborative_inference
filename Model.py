class Model:
    def __init__(self,name,Fi,Oi,Li,Si):

        self.name = name #name of the model
        self.Fi = Fi #computation needed per layer
        self.Oi = Oi #output data per layer
        self.Li = Li #number of model layer
        self.Si = Si #model's memory footprint
