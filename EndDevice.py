import dataclasses
from Model import Model


@dataclasses.dataclass
class EndDevice:
    ed_counter = 0

    comp_res: int #computation resource
    model: Model
    task_deadline: int #ti
    local_computation_power: int #fi_l
    transmission_power: int #p_i
    channel_coefficient: int #h_i

    @property
    def id(self) -> int:
        EndDevice.ed_counter += 1; return EndDevice.ed_counter

    '''
    #Coordinates of mobile user
    x: int
    y: int
    '''

    def local_inference_time(self, collab_infer: bool):
        pass

    def offloading_decision(self):
        pass

    def user_location(self):
        pass

    def end_device_delay(self):
        pass

