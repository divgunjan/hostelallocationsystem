from typing import List

class Student:
    def __init__(self, studentId, roomId, departmentTag, gender, capacity, isAvailable:bool):
        self.studentId = studentId
        self.roomId = roomId
        self.capacity =  capacity
        self.departmentTag=departmentTag
        self.gender = gender
        self.isAvailable = isAvailable
        self.occupants = []

class Room:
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
        
        if student1 != student2:
            if len(student1.occupants) <= len(student2.occupants) or len(student1.occupants)>=len(student2.occupants):
                try:
                    temp:int=student1
                    student1 = student2
                    student2 = temp
                except:
                    raise Exception(f"Either of the room capacities have been violated.")
                
            else:
                ...
        '''
        but if a room has 3 beds and another has 2 and one of the students in each wishes to swap, then what?
        hence, only a student in room with 2 beds can change to a room with 3 beds
        '''

    def getWaitlist(roomId):
        ...




