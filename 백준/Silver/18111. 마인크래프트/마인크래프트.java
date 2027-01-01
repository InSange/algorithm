import java.util.Scanner;

public class Main{
    public static void main(String[] args)
    {
        Scanner sc = new Scanner(System.in);
        int N = sc.nextInt();
        int M = sc.nextInt();
        int B = sc.nextInt();

        int[] l = new int[257];

        for(int i = 0; i < N*M; i++)
        {
            int height = sc.nextInt();
            l[height]++;
        }

        int time = 99999999, ground = 0;

        for(int target = 0; target < 257; target++)
        {
            int build = 0, destroy = 0;

            for(int i = 0; i < 257; i++)
            {
                if(l[i] == 0) continue;
                if(target > i)
                {
                    build += (target-i) * l[i];
                }
                else if(target < i)
                {
                    destroy += (i-target) * l[i];
                }
            }

            if(B - build + destroy < 0) continue;
            
            int curTime = build + (destroy*2);
            if(curTime < time)
            {
                time = curTime;
                ground = target;
            }
            else if(curTime == time)
            {
                ground = Math.max(target, ground);
            }
        }
        
        System.out.println(time + " " + ground);
    }
}