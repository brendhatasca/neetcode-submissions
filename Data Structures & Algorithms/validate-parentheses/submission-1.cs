public class Solution {
    public bool IsValid(string s) {
        Stack<char> chars = new Stack<char>();
        var matching = new Dictionary<char, char> {
            { ')', '(' },
            { '}', '{' },
            { ']', '[' }
        };

        foreach(char c in s){
            if (c == '(' || c == '{' || c == '[') {
                chars.Push(c);
            } else if (matching.ContainsKey(c)) {
                if (chars.Count == 0 || chars.Pop() != matching[c]) return false;
            }
        }

        return chars.Count==0;
    }
}
