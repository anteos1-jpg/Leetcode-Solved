import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for x in nums:
            if x in d:
                d[x]+=1
            else:
                d[x]=1
        # print(d)
        # return max(d, key= lambda x: d[x])
        arr = [(-v,k) for k, v in d.items()]
        heapq.heapify(arr)
        final = []
        # for x in range(0,k):
        #     final.append(arr[x][0])
        # print(arr)
        for x in range(k):
            freq,num = heapq.heappop(arr)
            final.append(num)
        return final

#make dictionary
#itr thru the dict, add 1 to the count of each val
#make an arr of tuples, freq and value in the dict
#turn arr into minheap
#make finall arr for our answer
#loop thru each val in range of k
#keep removing the smallest while adding the number to the array
#return that number