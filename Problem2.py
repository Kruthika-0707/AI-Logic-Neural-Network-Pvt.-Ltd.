import java.util.*;

class Codechef {
    public static void main(String[] args) 
    {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextInt()) return;
        int n = sc.nextInt();
        long[] arr = new long[n];
        for (int i = 0; i < n; i++) 
        {
            arr[i] = sc.nextLong();
        }
        long k = sc.nextLong();
        int maxLen = 0;
        int bestStart = 1;
        for (int i = 0; i < n; i++)
        {
            long minVal = arr[i];
            long maxVal = arr[i];
            for (int j = i; j < n; j++) 
            {
                if (arr[j] < minVal) minVal = arr[j];
                if (arr[j] > maxVal) maxVal = arr[j];
                if (maxVal - minVal > k) 
                {
                    break;
                }
                int currentLen = j - i + 1;
                if (currentLen > maxLen) 
                {
                    maxLen = currentLen;
                    bestStart = i + 1; 
                }
            }
        }

        System.out.println(maxLen + " " + bestStart);

        sc.close();
    }
}