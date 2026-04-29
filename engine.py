from typing import List

class Student:
    def __init__(self, roomId, departmentTag, gender, capacity):
        self.roomId = roomId
        self.capacity =  capacity
        self.departmentTag=departmentTag
        self.gender = gender
        self.occupants = []

class Room:
    # def Hostel(self):
    #     pass

    def __init__(self):
        self.rooms = {}
        self.student_to_room = {}

    '''
    roomId -> ordered(100<101 therefore, at 100th index, roomId = 100)
    '''

    def addRoom(self,roomId,capacity,gender,departmentTag):
        if roomId not in self.rooms:
            self.rooms[roomId] = Room(roomId,capacity,gender,departmentTag)
        else:
            print(f"Room wiht roomId: {roomId} already exists.")


    def applyForRoom():
        ...
    
    def cancelAllocation():
        ...

    def swapRooms():
        ...

    def getWaitlist(roomId):
        ...




