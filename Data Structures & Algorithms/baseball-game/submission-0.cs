public class Solution {
    public int CalPoints(string[] operations) {
        List<int> scores = new List<int>();

        for(int i=0; i < operations.Length; i++) {
            if (operations[i] == "+") {
                // add two last scores and add to list
                scores.Add(scores[scores.Count - 1] + scores[scores.Count - 2]);
            } else if (operations[i] == "D") {
                // multiply last two scores and add to list
                scores.Add(scores[scores.Count - 1] * 2);
            } else if (operations[i] == "C") {
                // remove last score
                scores.RemoveAt(scores.Count - 1);
            }
            else {
                scores.Add(int.Parse(operations[i]));
            }
        }

        return scores.Sum();
    }
}