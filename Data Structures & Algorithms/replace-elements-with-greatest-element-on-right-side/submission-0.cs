public class Solution {
    public int[] ReplaceElements(int[] arr) {
        
        for(int i=0; i < arr.Length; i++) {
            int highest = -1;

            for(int j=i+1; j < arr.Length; j++){
                if (arr[j] > highest) {
                    highest = arr[j];
                }
            }

            arr[i] = highest;
        }
        return arr;
    }
}