from abc import ABC, abstractmethod
from datetime import datetime
import heapq
from typing import List

def swap(x:int,y:int):
    return y,x

# class Student:
#     def __init__(self, studentId, roomId, departmentTag, gender, capacity, isAvailable:bool):
#         self.studentId = studentId
#         self.roomId = roomId
#         self.capacity =  capacity
#         self.departmentTag=departmentTag
#         self.gender = gender
#         self.isAvailable = isAvailable
#         self.occupants = []
    
class Student(ABC):
    def __init__(self, studentId, name, gender, cgpa, departmentTag):
        self.studentId = studentId
        self.name = name
        self.gender=gender
        self.cgpa = cgpa 
        self.departmentTag = departmentTag
        self.appliedAt = datetime.now()
        self.currRoomId = None

    @abstractmethod
    def priority(self) -> tuple:
        ...

class ExchangeStudent(Student):
    def priority(self):
        return (0, -self.cgpa, self.appliedAt)

class Senior(Student):
    def priority(self):
        return (1, -self.cgpa, self.appliedAt)

class Junior(Student):
    def priority(self):
        return (2, -self.cgpa, self.appliedAt)

class Room(ABC):
    def __init__(self, roomId, capacity, gender, departmentTag):
        self.roomId = roomId
        self.capacity = capacity
        self.gender = gender
        self.departmentTag = departmentTag
        self.occupants: List[str] = []
        self.waitlist : list = []

        def isFull(self):
            def __init__(self, roomId, gender, departmentTag):
                # super method
                ...

class SingleRoom(Room):
    ...

class SharedRoom(Room):
    ...


# class Room:
    # def Hostel(self):
    #     pass

    def __init__(self):
        self.rooms = {}
        self.student_to_room = {}

    '''
    roomId -> sorted(100<101 therefore, at 100th index, roomId = 100)
    '''

    def addRoom(self,roomId,capacity,gender,departmentTag, isAvailable):
        if roomId not in self.rooms:
            self.rooms[roomId] = Room(roomId,capacity,gender,departmentTag, isAvailable=False)        

        else:
            print(f"Room with roomId: {roomId} already exists.")

    # def roomOccupants(self, roomId):
    #     room =  self.rooms.get(roomId)
    #     return room.occupants if room else []

    def applyForRoom(self,studentId,roomId):
        room = self.rooms.get(roomId)
        # debug: print the type of studentId
        print(f"type of studentId: {type(studentId)}")
        if not room:
            print("Room not found")
            return
        
        if studentId not in room.occupants:
            if len(room.occupants)<room.capacity:
                room.occupants.append(studentId)
                self.student_to_room[studentId] = roomId
                print(f"Student: {studentId} assigned to room: {roomId}")
            else:
                print("Room is full.")

        # student = self.rooms.get(studentId)
        # if student not in self.occupants:
        #     self.rooms[roomId] = studentId #roomId:studentId
        #     student.append(self.occupants)
            
    def cancelAllocation(self, roomId, studentId):
        room = self.rooms.get(roomId)

        if not room:
            return f"Room not found"

        if studentId in room.occupants:
            del self.student_to_room[studentId]

    # swapping rooms = swapping students

    def swapRooms(self,roomId,studentId):
        room = self.rooms.get(roomId)
        #fetch roomId of student1 and then student2
        student1 = self.student_to_room.get(studentId) #room of student1
        student2 = self.student_to_room.get(studentId) #room of student2
        
        if student1 in room.occupants and student1 is not None:
            pass
        else:
            self.applyForRoom(studentId=student1,roomId=roomId)

        if student2 in room.occupants and student2 is not None:
            pass
        else:
            self.applyForRoom(studentId=student2,roomId=roomId)

        #if roomId of student1 != roomId of student2, then swap
        
        # temp:int = 0
        if student1 != student2:
            if len(student1.occupants) == len(student2.occupants):
                # temp = student1
                # student1 = student2
                # student2 = temp
                swap(student1,student2)

    def getWaitlist(self,studentId):
        print(f"List of studentIds:\n")
        for i in self.student_to_room[studentId]:
            return i

    def getRoomOccupants(self,roomId, StudentId):
        room = self.rooms.get(roomId)
        student = self.student_to_room.get(StudentId)
        if len(room.occupants) is not None:
            return student
        else:
            return f"Room is empty."