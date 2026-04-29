#include<bits/stdc++.h>
using namespace std;

int roomId, studentId, capacity;
int cgpa;
string departmentTag, name;
char gender; //M/F
bool isAvailable = true;

int totStudents=15;
// int totRooms = 10;
int currentOccupancy = 0;

vector<string> studentType = {"exchange","non-exchange"};
vector<int> year = {1,2,3,4};
vector<char> gender = {'M','F'};

map<int, int> roomPP; //rooms = 0, students = 0

vector<int> allocation(10); //studentId is allocated or Not
vector<int> totRooms(10);

vector<vector<int>> roomCapacity;


class HostelAllocationSystem{
public:
    int allocateRoom(int studentId,string studentType,int year, int cgpa, int priority){
        for(int i=0;i<allocation.size();i++){
            if(studentId != allocation[i]){
                if(currentOccupancy < totRooms.size()){
                    allocation[i] = studentId;           
                }
            }         
        }
        for(auto it:roomPP){
            it.second() == studentId;
        }
    }
    int addRoom(int roomId,string studentType, int capacity, string departmentTag, string gender){
        for(int i=0;i<totRooms.size();i++){
            if(roomId!=totRooms[i]){
                totRooms.push_back(roomId);
            }
        }

        if(roomId>100&&roomId<=103){
            
        }
    }
};

