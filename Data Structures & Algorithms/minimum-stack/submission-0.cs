public class MinStack {

    private int[] stack; 
    private int[] mins;
    private int count;
    private int min;

    public MinStack() {
        stack = new int[30000];
        mins = new int[30000];
        count = 0;
    }
    
    public void Push(int val) {
        stack[count] = val; // assign val to elemenet at index count

        if (count==0 || stack[count] < mins[count-1]) {
            mins[count] = stack[count];
        } else {
            mins[count] = mins[count-1];
        }

        count++;
    }
    
    public void Pop() {
        count--; // can just decrease count because Push will ovewrite the next element
    }
    
    public int Top() {
        return stack[count-1]; // -1 because count always points to the next slot
    }
    
    public int GetMin() {
        return mins[count-1];
    }
}
