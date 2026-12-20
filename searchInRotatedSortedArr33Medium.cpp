class Solution {
public:
    int search(vector<int>& nums, int target) {
        vector<int>::iterator it=find(nums.begin(),nums.end(),target);
        if(it!=nums.end()){
            return distance(nums.begin(),it);
        }else{
            return -1;
        }
    }
};

//loop through the vector using the find variable for the target
//if its found before the end, return the index
//else return nothing