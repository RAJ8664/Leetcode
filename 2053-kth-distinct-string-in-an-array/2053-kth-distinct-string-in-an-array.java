class Solution {
    public String kthDistinct(String[] arr, int k) {
        int n = arr.length;
        HashMap<String, Integer> map = new HashMap<>();
        for (int i = 0; i < n; i++) map.put(arr[i] , map.getOrDefault(arr[i], 0) + 1);
        ArrayList<String> res = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (map.get(arr[i]) == 1) res.add(arr[i]);
        }
        if(res.size() < k) return "";
        else return res.get(k - 1);
    }
}