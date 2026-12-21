import java.util.*;
class Solution {
    public boolean isValid(String s) {

        Stack<Character> parenth = new Stack<>();

        for(char ch : s.toCharArray()) {

            if(ch == '(' || ch == '{' || ch == '[') {
                parenth.push(ch);
            }

            else if(ch == ')') {
                if(!parenth.isEmpty() && parenth.peek() == '(') {
                    parenth.pop();
                }
                else {
                    return false;
                }
            }

            else if(ch == '}') {
                if(!parenth.isEmpty() && parenth.peek() == '{') {
                    parenth.pop();
                }
                else {
                    return false;
                }
            }

            else if(ch == ']') {
                if(!parenth.isEmpty() && parenth.peek() == '[') {
                    parenth.pop();
                }
                else {
                    return false;
                }
            }
        }

        return parenth.isEmpty();
    }
}
