class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        List<List<Integer>> arr1=new ArrayList();
        for(int i=0;i<nums.length-2;i++){
            for(int j=i+1;j<nums.length-1;j++){
                for(int w=j+1;w<nums.length;w++){
                if(nums[i]+nums[j]+nums[w]==0){
                    List<Integer> arr = new ArrayList<>();
                    arr.add(nums[i]);
                    arr.add(nums[j]);
                    arr.add(nums[w]);
                    Collections.sort(arr);
                    if(! arr1.contains(arr)){
                        arr1.add(arr);
                    }
                }
                }
            }
        } 
     return arr1; 
        
    }
}
