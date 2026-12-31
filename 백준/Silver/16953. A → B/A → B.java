import java.util.Scanner;

public class Main{
    public static void main(String[] args)
    {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int cnt = 0;

        while(a < b)
        {
            if(b % 2 == 0)
            {
                b /= 2;
            }
            else if(b % 10 == 1)
            {
                b /= 10;
            }
            else
            {
                break;
            }

            cnt++;
        }

        if(a == b) System.out.println(cnt+1);
        else System.out.println(-1);
    }
}