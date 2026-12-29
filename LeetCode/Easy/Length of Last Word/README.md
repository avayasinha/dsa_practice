# Length of Last Word

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python |
| **Solved On** | December 29, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/length-of-last-word/) |
| **Runtime** | 1 ms |
| **Memory** | 12.2 MB |

## Problem Description

<p>Given a string <code>s</code> consisting of words and spaces, return <em>the length of the <strong>last</strong> word in the string.</em></p>

<p>A <strong>word</strong> is a maximal <span data-keyword="substring-nonempty" class=" cursor-pointer relative text-dark-blue-s text-sm"><button type="button" aria-haspopup="dialog" aria-expanded="false" aria-controls="radix-_r_4d_" data-state="closed" class="">substring</button></span> consisting of non-space characters only.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> s = "Hello World"
<strong>Output:</strong> 5
<strong>Explanation:</strong> The last word is "World" with length 5.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> s = "   fly me   to   the moon  "
<strong>Output:</strong> 4
<strong>Explanation:</strong> The last word is "moon" with length 4.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre><strong>Input:</strong> s = "luffy is still joyboy"
<strong>Output:</strong> 6
<strong>Explanation:</strong> The last word is "joyboy" with length 6.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 10<sup>4</sup></code></li>
	<li><code>s</code> consists of only English letters and spaces <code>' '</code>.</li>
	<li>There will be at least one word in <code>s</code>.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: ✅97.43%🔥Easy Solution🔥with explanation🔥
**Author**: [@MrAke](https://leetcode.com/MrAke/)
**Upvotes**: 332 👍
**Link**: [View Original Post](https://leetcode.com/problems/length-of-last-word/solutions/4954087/)

---

# Intuition
#### To solve this problem, we need to find the last word in the string and return its length. We can achieve this by splitting the string into words and then returning the length of the last word.

---

# Approach
#### 1. Strip trailing whitespaces from the input string using the `strip()` method.
#### 2. Split the string into words using the `split()` method.
#### 3. If there are no words after stripping whitespaces, return 0.
#### 4. Otherwise, return the length of the last word, which is the last element in the list of words.

---
# Time complexity:

##### 1. Stripping trailing whitespaces takes linear time, so it\'s $$O(n)$$ where $$n$$ is the length of the input string.
##### 2. Splitting the string into words also takes linear time, so it\'s also $$O(n)$$.
##### 3. The overall time complexity is $$O(n)$$.

---
# Space complexity:
#### We store the list of words, which could take up to $$O(n)$$ space if all characters in the input string are non-whitespace.
---
# Code

```python []
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        words = s.strip().split()
        
        if not words:
            return 0
        
        return len(words[-1])
```
```C++ []
class Solution {
public:
    int lengthOfLastWord(string s) {
        int length = 0;
        bool counting = false;
        
        for (int i = s.length() - 1; i >= 0; i--) {
            if (s[i] != \' \') {
                counting = true;
                length++;
            }
            else if (counting) {
                break;
            }
        }
        
        return length;
    }
};
```
```java []
class Solution {
    public int lengthOfLastWord(String s) {
        s = s.trim();
        
        int length = 0;
        for (int i = s.length() - 1; i >= 0; i--) {
            if (s.charAt(i) != \' \') {
                length++;
            }
            else if (length > 0) {
                break;
            }
        }
        
        return length;
    }
}

```
```javascript []
var lengthOfLastWord = function(s) {
    s = s.trim();
    
    let length = 0;
    for (let i = s.length - 1; i >= 0; i--) {
        if (s[i] !== \' \') {
            length++;
        }
        else if (length > 0) {
            break;
        }
    }
    
    return length;
};

```
```C# []
public class Solution {
    public int LengthOfLastWord(string s) {
        s = s.Trim();
        
        int length = 0;
        for (int i = s.Length - 1; i >= 0; i--) {
            if (s[i] != \' \') {
                length++;
            }
            else if (length > 0) {
                break;
            }
        }
        
        return length;
    }
}

```
----

![Screenshot 2023-08-20 065922.png](https://assets.leetcode.com/users/images/8ee85dd9-9d52-4b55-94e9-7f1f1af4ff4e_1711930468.0752509.png)














</details>
