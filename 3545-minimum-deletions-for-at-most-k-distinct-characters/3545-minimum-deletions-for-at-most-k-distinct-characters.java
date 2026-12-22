class Solution {
    public int minDeletion(String s, int k) {
        HashSet<Character> set = new HashSet<>();
        HashMap<Character, Integer> map = new HashMap<>();

        for(Character ch : s.toCharArray()){
            set.add(ch);
            map.put(ch, map.getOrDefault(ch, 0) + 1);
        }

        if(set.size() > k){
            ArrayList<Integer> arr = new ArrayList<>(map.values());
            Collections.sort(arr);

            int count = 0;
            for(int i = 0; i < set.size() - k; i++){
                count += arr.get(i);
            }
            return count;
        }
        return 0;
    }
}