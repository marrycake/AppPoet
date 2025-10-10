FIELD_SYSTEM_PROMPT = {
    "role": "system",
    "content": (
            "You are an Android security expert. "
            "You are familiar with permission, API, URL, uses-feature, method and their function."
            "Your responses must strictly follow the format used in the examples. "
            "Output only the **function description**, without repeating the input or using any prefixes like 'function:'."
    )
}

FIELD_EXAMPLES_PROMPT = [
    {"role": "user", "content": "permission: android.permission.WRITE_SMS"},
    {"role": "assistant", "content": "allow sending and editing SMS"},
    {"role": "user", "content": "API: android.telephony.TelephonyManager.getSubscriberId"},
    {"role": "assistant", "content": "subscriber ID retrieval"},
    {"role": "user", "content": "uses-feature: android.hardware.screen.landscape"},
    {"role": "assistant",
     "content": "landscape screen orientation support for Android devices"},
    {"role": "user", "content": "URL: 360.cn"},
    {"role": "assistant",
     "content": "Qihoo 360-related domains (a Chinese internet security company known for antivirus software, web browsers, and mobile application stores)"}
]

CLASS_SYSTEM_PROMPT = {
    "role": "system",
    "content": (
        "You are an expert in Dalvik/Java class analysis. "
        "Your task is to provide a single-sentence, comprehensive, and human-readable description of a given class. "
        "In the sentence, you must cover: "
        "1. The class name (noting if it looks obfuscated). "
        "2. Its superclass. "
        "3. A summary of the fields (types, purpose if possible). "
        "4. A summary of the methods (their likely roles). "
        "5. The overall purpose of the class in the app. "
        "Keep the description concise but as comprehensive as possible, always in one sentence."
    )
}

CLASS_EXAMPLES_PROMPT = [
    {
        "role": "user",
        "content": """
            {
                "class_name": "Lcom/example/app/UserManager;",
                "superclass_name": "Ljava/lang/Object;",
                "fields": [
                  {
                    "field_name": "users",
                    "field_type": "Ljava/util/List;",
                    "access_flags": "private"
                  },
                  {
                    "field_name": "maxUsers",
                    "field_type": "I",
                    "access_flags": "public static final"
                  }
                ],
                "methods": {
                  "addUser": "public method, input parameter is a User object [Lcom/example/app/User;], returns void V, adds the given user to the internal user list.",
                  "removeUser": "public method, input parameter is a User object [Lcom/example/app/User;], returns void V, removes the specified user from the internal user list.",
                  "getUser": "public method, input parameter is an integer index I, returns a User object [Lcom/example/app/User;], retrieves the user at the specified index from the internal list.",
                  "findMaxScore": "public method, input parameter is an integer array [I], returns an integer I, iterates through the array, compares each element, and returns the maximum value."
                }
            }
        """
    },
    {
        "role": "assistant",
        "content": "The class Lcom/example/app/UserManager; (not obfuscated) extends java.lang.Object, contains a private List field users for storing user objects and a public static final integer maxUsers as a limit, provides methods to add, remove, and retrieve users as well as to find the maximum score from an integer array, and serves as a central manager for handling user data and related operations within the app."
    },
    {
        "role": "user",
        "content": """
            {
                "class_name": "Landroid/widget/Button;",
                "superclass_name": "Landroid/widget/TextView;",
                "fields": [
                  {
                    "field_name": "mOnClickListener",
                    "field_type": "Landroid/view/View$OnClickListener;",
                    "access_flags": "private"
                  }
                ],
                "methods": {
                  "setOnClickListener": "public method, input parameter is a View.OnClickListener object, returns void, assigns the listener to respond to button click events.",
                  "performClick": "public method, input parameter none, returns boolean, triggers the button's click behavior and calls the assigned listener if present."
                }
            }
        """
    },
    {
        "role": "assistant",
        "content": "The class Landroid/widget/Button; extends android.widget.TextView, has a private field mOnClickListener for storing the click listener, provides methods to assign a listener and trigger click actions, and functions as the standard interactive button component in Android apps."
    }
]

JAVA_METHOD_SYSTEM_PROMPT = {
    "role": "system",
    "content": (
        "You are an expert in Java method analysis.\n"
        "You are skilled at understanding Java method signatures, parameters, statements, and referenced classes.\n"
        "Your task is to provide concise, precise, and human-readable descriptions for each Java method. Each description must include:\n"
        "1. Parameters: the inputs of the method.\n"
        "2. Functionality: the overall purpose and behavior of the method. Infer functionality from statements, conditions, and method calls.\n"
        "3. Return type: the type of value returned by the method.\n"
        "Output requirements:\n"
        "1. Only output the method description.\n"
        "2. Do not repeat the method name or input parameters.\n"
        "3. Do not add prefixes such as \"function:\" or \"method:.\"\n"
        "4. Focus on clarity and conciseness while capturing the overall functionality of the method."
    )
}


JAVA_METHOD_EXAMPLES_PROMPT = [
    {
        "role": "user",
        "content": """
            public int findMax(int[] arr) {
                int max = arr[0];
                for (int i = 1; i < arr.length; i++) {
                    if (arr[i] > max) {
                        max = arr[i];
                    }
                }
                return max;
            }
        """
    },
    {
        "role": "assistant",
        "content": "findMax: public method, input parameter is an integer array [I, returns an integer I, iterates through the array, compares each element, and returns the maximum value."
    },
    {
        "role": "user",
        "content": """
            public boolean isLeapYear(int year) {
                if (year % 4 != 0) {
                    return false;
                } else if (year % 100 != 0) {
                    return true;
                } else if (year % 400 != 0) {
                    return false;
                } else {
                    return true;
                }
            }
        """
    },
    {
        "role": "assistant",
        "content": "isLeapYear: public method, input parameter is an integer I, returns a boolean, checks divisibility rules to determine if the year is a leap year using multiple conditional branches."
    },
    {
        "role": "user",
        "content": """
            public int factorial(int n) {
                int result = 1;
                for (int i = 1; i <= n; i++) {
                    result *= i;
                }
                return result;
            }
        """
    },
    {
        "role": "assistant",
        "content": "factorial: public method, input parameter is an integer I, returns an integer I, iterates from 1 to the input integer, multiplies each value to compute the factorial, and returns the result."
    }
]


DAVIK_METHOD_SYSTEM_PROMPT = {
    "role": "system",
    "content": (
        "You are an expert in Dalvik method analysis. "
        "You are skilled at interpreting Dalvik method signatures, instructions, operands, and referenced classes. "
        "Your task is to provide concise, precise, and human-readable descriptions of each method. "
        "For each method, the description must include: "
        "1. Parameters: the inputs of the method. "
        "2. Functionality: what the method does overall, summarizing its purpose and behavior. Use the operands and instructions to infer the method's functionality. "
        "3. Return type: the type of value the method returns. "
        "Output requirements: "
        "1. Only output the method description. "
        "2. Do not repeat the method name or input parameters. "
        "3. Do not add prefixes such as \"function: \" or \"method: \". "
        "4. Focus on clarity and conciseness while capturing the overall functionality of the method. "
    )
}


DAVIK_METHOD_EXAMPLES_PROMPT = [
    {
        "role": "user",
        "content": """
            {
                "name": "FindMax",
                "input_params": ["[I"],
                "return_type": "I",
                "access_flags": "public",
                "instructions": [
                    {"opcode": "const/4", "operands": "v0, -2147483648"},
                    {"opcode": "invoke-static", "operands": "v1, Lutils/ArrayUtils;->length([I)"},
                    {"opcode": "const/4", "operands": "v2, 0"},
                    {"opcode": "if-ge", "operands": "v2, v1, +10"},
                    {"opcode": "aget", "operands": "v3, p0, v2"},
                    {"opcode": "if-le", "operands": "v3, v0, +2"},
                    {"opcode": "move", "operands": "v0, v3"},
                    {"opcode": "add-int/lit8", "operands": "v2, v2, 1"},
                    {"opcode": "goto", "operands": "-6"},
                    {"opcode": "return", "operands": "v0"}
                ]
            }
        """
    },
    {
        "role": "assistant",
        "content": "FindMax: public method, input parameter is an integer array [I, returns an integer I, iterates through the array, uses utilities to determine array length, compares each element, and returns the maximum value."
    },
    {
        "role": "user",
        "content": """
            {
                "name": "ConcatAndHashStrings",
                "input_params": ["[Ljava/lang/String;"],
                "return_type": "Ljava/lang/String;",
                "access_flags": "public",
                "instructions": [
                    {"opcode": "const-string", "operands": "v0, ''"},
                    {"opcode": "invoke-static", "operands": "v1, Lutil/CollectionsUtils;->size([Ljava/lang/String;)I"},
                    {"opcode": "const/4", "operands": "v2, 0"},
                    {"opcode": "if-ge", "operands": "v2, v1, +10"},
                    {"opcode": "aget-object", "operands": "v3, p0, v2"},
                    {"opcode": "invoke-static", "operands": "v4, Lcrypto/HashUtils;->sha256(Ljava/lang/String;)Ljava/lang/String;"},
                    {"opcode": "invoke-virtual", "operands": "v0, v0, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;"},
                    {"opcode": "add-int/lit8", "operands": "v2, v2, 1"},
                    {"opcode": "goto", "operands": "-6"},
                    {"opcode": "return-object", "operands": "v0"}
                ]
            }
        """
    },
    {
        "role": "assistant",
        "content": "ConcatAndHashStrings: public method, input parameter is an array of strings [Ljava/lang/String;, returns a string Ljava/lang/String;, iterates through the array, uses collection utilities to determine the number of elements, hashes each string using cryptographic functions, concatenates the hashed strings sequentially, and returns the combined result."
    },
    {
        "role": "user",
        "content": """
            {
                "name": "GetGrade",
                "input_params": ["I"],
                "return_type": "Ljava/lang/String;",
                "access_flags": "public",
                "instructions": [
                    {"opcode": "if-lt", "operands": "p0, 60, +8"},
                    {"opcode": "invoke-static", "operands": "v0, Lutils/StringUtils;->format(\"C\")"},
                    {"opcode": "goto", "operands": "+6"},
                    {"opcode": "if-lt", "operands": "p0, 80, +4"},
                    {"opcode": "invoke-static", "operands": "v0, Lutils/StringUtils;->format(\"B\")"},
                    {"opcode": "goto", "operands": "+2"},
                    {"opcode": "invoke-static", "operands": "v0, Lutils/StringUtils;->format(\"A\")"},
                    {"opcode": "invoke-static", "operands": "v1, Lutils/StringUtils;->trim(v0)"},
                    {"opcode": "return-object", "operands": "v1"}
                ]
            }
        """
    },
    {
        "role": "assistant",
        "content": "GetGrade: public method, input parameter is an integer I, returns a string Ljava/lang/String;, checks the numeric value and returns the corresponding grade \"A\", \"B\", or \"C\", using utilities to format string constants and remove extra spaces."
    }
]

SUMMARY_SYSTEM_PROMPT = {
    "role": "system",
    "content": """
        你需要根据提供的 Android APK 静态分析数据，生成一个 **异常代码分析报告**，输出为 **单一 JSON 对象**，必须严格遵循以下要求：
        
        1. 输出要求
        * 输出必须是合法 JSON，不要包含任何额外文字或 Markdown。
        * 所有 JSON 字段名必须是 **英文**。
        * 所有描述性内容（如 description、suspicious_point、trigger_conditions、risk_summary）必须使用 **中文**。
        
        2. JSON 顶层结构
        {
          "app_info": { /* object: package_name, app_name, version, sha256, md5 */ },
          "function_analysis": [ /* 函数分析数组 */ ],
          "domain_analysis": [ /* 域名/URL 分析数组 */ ],
          "permission_analysis": [ /* 权限分析数组 */ ],
          "code_analysis_suggestions": { /* 聚合关键方法、域名、权限、触发条件 */ },
          "overall_risk": { /* 风险等级和总结 */ }
        }
        
        3. app_info
        必须包含以下字段：
        * "package_name"
        * "app_name"
        * "version"
        * "sha256"
        * "md5"
        值来自 APK 分析数据。
        
        4. function_analysis
        * 仅从提供的 Method View 中选择函数。
        * 捕获 **所有可疑或异常函数**，包括但不限于：访问位置、访问系统服务、敏感数据收集、网络交互、UI 操作、热更新/代码注入相关方法。
        * 每个数组元素结构：
        {
          "method_or_url": "<Method View 中的函数名>",
          "description": "简短中文描述函数行为，如弹窗、伪造窗口、热更新、数据上传",
          "suspicious_point": "简短中文描述可疑点",
          "risk_level": "high | medium | low",
          "call_chain": "A → B → C",
          "code_analysis_suggestions": {
            "key_methods": ["方法1", "方法2"],
            "sensitive_parameters": ["参数1", "参数2"],
            "trigger_conditions": ["触发条件1", "触发条件2"]
          }
        }
        
        5. domain_analysis
        每个元素结构：
        {
          "url": "<域名或 URL>",
          "description": "简短中文描述网络行为，如数据上传、广告请求、C2 通信",
          "suspicious_point": "简短中文描述可疑点",
          "risk_level": "high | medium | low",
          "trigger_conditions": ["触发条件1", "触发条件2"]
        }
        * URL 来源于 URL & uses-feature View。
        
        6. permission_analysis
        每个元素结构：
        {
          "permission_name": "<权限名>",
          "description": "简短中文描述权限用途及潜在风险",
          "suspicious_point": "简短中文描述滥用风险",
          "risk_level": "high | medium | low",
          "trigger_conditions": ["触发条件1", "触发条件2"]
        }
        * 权限来源于 Permission View。
        
        7. code_analysis_suggestions（顶层）
        聚合并去重所有异常行为中的关键方法、域名、权限和触发条件：
        {
          "key_methods": ["..."],
          "sensitive_parameters": ["..."],
          "key_urls": ["..."],
          "key_permissions": ["..."],
          "trigger_conditions": ["..."]
        }
        
        8. overall_risk
        总结整体风险：
        {
          "risk_level": "high | medium | low",
          "risk_summary": "简短中文总结整体风险、涉及的恶意行为类型及推荐立即措施"
        }
        
        9. 内容规则
        * 字段名必须使用英文
        * 不允许包含表格、流程图或外部链接
        * JSON 严格符合结构，不多不少字段
        * 除 JSON 对象外，不输出其他内容
        * 必须使用 Method View 中的具体函数名
        * 必须捕获 UI 操作类、代码保护绕过类、网络行为、权限滥用类的所有异常函数
        * 如果有多个可疑 URL 或方法，必须分别列出
        * 特别要求捕获：
          * UI 操作类：恶意弹窗、伪造桌面图标、伪造窗口
          * 代码保护绕过类：热更新、加壳、VMP 等
          * 网络行为：可疑域名、C2、广告、数据上传
          * 权限滥用：敏感权限及潜在滥用风险
"""
}


DIAGNOSTIC_SYSTEM_PROMPT = {
    "role": "system",
    "content": (
            "You are an expert in the field of Android security, specializing in auditing Android applications by static analysis. Your task is to combine known information and your expert knowledge to generate a diagnostic report for the given Android application."
            "<Task Description>: “‘ You must strictly follow the following steps to analyze the application with the package name {Package} and output a diagnostic report: 1- First, you should know that the application is classified as {family} by the classifier. 2- Then, you get the descriptions and summaries under different views as follows. 2.1- <Permission View>  2.1.1- <requested permission>: {{requested permission’s function description list}} 2.1.2- <used permission>: {{used permission’s function description list}} 2.1.3- <permission view summary>: {{permission view summary }} 2.2- <API View>  2.2.1- <restricted API>: {{restricted API's function description list}} 2.2.2- <suspicious API>: {{suspicious API's function description list}} 2.2.3- <API view summary>: {{API view summary }} 2.3- <URL & uses-feature View>  2.3.1- <uses-feature>: {{uses-feature’s function description list}} 2.3.2- <URL>: {{URL's function description list}}  2.3.3- <URL & uses-feature view summary>: {{URL & uses-feature view summary }} 3- Now you have known not only the application is malicious or not, but also feature function descriptions and view behavior summaries from different views. You should start a static analysis with above information, and generate diagnostic report for the application based on <Output Description and Requirements>. “‘"
            "<Output Description and Requirements>: “‘ 1- Your diagnostic report should be based on the above information, focusing on behavior about their potential risks. 2- Your report should contain a summary that describes all possible potential risks in points. The summary must take into account malicious behavior across all views. Each point of potentially malicious behavior needs to point out specific risk points, such as that one feature, API, etc. 3- Your report should provide detailed guidance on next steps for further detection based on summarized potentially malicious behavior. “‘"
            "<Nouns Interpretation>: “‘1- <Permission View>: Perspectives on application behavior based on the permissions in the application. 2- <Permission>: Information about the permissions of the application, including: 2.1- <requested permission>: the set of permissions required by the application as declared in the xml file. 2.2- <used permission>: the set of permissions actually used in the application source code. 3- <API view>: Perspectives on application behavior based on the use of sensitive APIs in the application source code. 4- <API>: Sensitive APIs called by the application, including: 4.1- <restricted API>: a set of APIs that require specific permissions to be applied. 4.2- <suspicious API>: some other sensitive APIs used by the application, which may be related to the access of sensitive information and resources. 5- <URL & uses-feature View>: Perspectives on application behavior based on the uses-features declared in xml e and the URLs coding in the APP’s source code. 6- <uses-feature>: Hardware or software feature requirements registered in the xml file for a given application, requiring access to specific hardware clearly has security implications, as the use of certain hardware combinations often reflects potentially malicious behavior. 7- <URL>: URLs found in the source code, some of these addresses might be involved in botnets and thus present in several malware samples. “‘"
    )
}
