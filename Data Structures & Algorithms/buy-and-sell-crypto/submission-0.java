class Solution {
    public int maxProfit(int[] prices) {
        int highestprice=0;
        for(int i=0,w=1;w<prices.length;w++){
            int left_buy =i;
            int right_sell =w;
            if(prices[left_buy]>prices[right_sell]){
                i=w;
                w=i+1;
            }
            if(prices[right_sell]-prices[left_buy]>highestprice){
                highestprice=prices[right_sell]-prices[left_buy];
            }
        }
        return highestprice;
        
    }
}
