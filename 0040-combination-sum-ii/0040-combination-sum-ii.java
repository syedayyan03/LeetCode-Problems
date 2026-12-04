class Solution {
    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);
        List<List<Integer>> ans = new ArrayList<>();
        back(candidates, target, 0, 0, new ArrayList<>(), ans);
        return ans;
    }

    void back(int[] arr, int target, int i, int total, List<Integer> temp, List<List<Integer>> ans) {
        if (total == target) {
            ans.add(new ArrayList<>(temp));
            return;
        }
        if (total > target || i >= arr.length) {
            return;
        }
        for (int j = i; j < arr.length; j++) {
            if (j > i && arr[j] == arr[j - 1])
            continue;
            temp.add(arr[j]);
            back(arr, target, j + 1, total + arr[j], temp, ans);
            temp.removeLast();
        }
    }
}