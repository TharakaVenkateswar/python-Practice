import java.util.*;
class day1{
    public static void main(String[] args){
        Scanner sc=new Scanner(System.in);
        int[] arr={1,2,3,4,5,7,8,9};
        int n=arr.length;
        if(n%2==1){
            int middle=arr[n/2];
            System.out.println(middle);
        }else{
            int middle=arr[n/2-1];
            int middle1=arr[n/2];
            int avg=(middle+middle1)/2;
            System.out.println(avg);
        }
        sc.close();

    }
}