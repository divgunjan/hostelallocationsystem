#include<iostream>
#include<vector>
#include<map>
#include<string>
using namespace std;


class Room{
public:
    int roomId;
    int capacity;
    string departmentTag;
    string gender;
    vector<int> occupants;

    Room(int id, int cap, string dept, string g):
    roomId(id), capacity(cap), departmentTag(dept), gender(g){}
};

class HostelAllocationSystem{
private:
    map<int,Room*> rooms;
    map<int, int> studentToRoom;

public:
    void addRoom(int roomId, int capacity, string dept, string gender){
        if(rooms.find(roomId) == rooms.end()){
            rooms[roomId] == new Room(roomId, capacity, dept, gender);
        }
    }
};

