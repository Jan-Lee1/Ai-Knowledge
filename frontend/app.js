// ==========================================
// API 地址
// ==========================================

const API_BASE_URL =
    "http://127.0.0.1:8000";


// ==========================================
// 获取页面元素
// ==========================================

const fileInput =
    document.getElementById("fileInput");

const uploadButton =
    document.getElementById("uploadButton");

const documentList =
    document.getElementById("documentList");

const questionInput =
    document.getElementById("questionInput");

const sendButton =
    document.getElementById("sendButton");

const chatMessages =
    document.getElementById("chatMessages");


// ==========================================
// 添加聊天消息
// ==========================================

function addMessage(
    text,
    type
) {

    const message =
        document.createElement("div");

    message.className =
        `message ${type}-message`;

    message.textContent =
        text;

    chatMessages.appendChild(
        message
    );

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


// ==========================================
// 检查后端连接
// ==========================================

async function checkApi() {

    try {

        const response =
            await fetch(
                `${API_BASE_URL}/`
            );

        const data =
            await response.json();

        console.log(
            "API连接成功:",
            data
        );

    } catch (error) {

        console.error(
            "API连接失败:",
            error
        );
    }
}


// ==========================================
// 获取知识库文件列表
// ==========================================

async function loadDocuments() {

    try {

        const response =
            await fetch(
                `${API_BASE_URL}/documents`
            );

        if (!response.ok) {

            throw new Error(
                `获取文件列表失败：${response.status}`
            );
        }

        const data =
            await response.json();

        console.log(
            "知识库文件:",
            data
        );

        documentList.innerHTML = "";

        const documents =
            data.documents || [];

        // 没有文件
        if (documents.length === 0) {

            const li =
                document.createElement("li");

            li.textContent =
                "暂无文件";

            documentList.appendChild(
                li
            );

            return;
        }

        // ======================================
        // 创建文件列表
        // ======================================

        documents.forEach(
            function(filename) {

                // 创建列表项
                const li =
                    document.createElement("li");

                // 创建文件名称
                const name =
                    document.createElement("span");

                name.textContent =
                    filename;


                // ==================================
                // 创建删除按钮
                // ==================================

                const deleteButton =
                    document.createElement("button");

                deleteButton.textContent =
                    "删除";

                deleteButton.className =
                    "delete-button";


                // ==================================
                // 删除按钮事件
                // ==================================

                deleteButton.addEventListener(
                    "click",
                    function () {

                        deleteDocument(
                            filename
                        );

                    }
                );


                // ==================================
                // 添加到列表
                // ==================================

                li.appendChild(
                    name
                );

                li.appendChild(
                    deleteButton
                );

                documentList.appendChild(
                    li
                );
            }
        );

    } catch (error) {

        console.error(
            "加载知识库失败:",
            error
        );

        documentList.innerHTML =
            "<li>无法加载知识库</li>";
    }
}


// ==========================================
// 删除知识文件
// ==========================================

async function deleteDocument(
    filename
) {

    // ======================================
    // 第一步：确认删除
    // ======================================

    const confirmed =
        confirm(
            `确定要删除文件「${filename}」吗？`
        );

    if (!confirmed) {

        return;
    }


    try {

        // ==================================
        // 调用 DELETE API
        // ==================================

        const response =
            await fetch(
                `${API_BASE_URL}/documents/${encodeURIComponent(filename)}`,
                {
                    method: "DELETE"
                }
            );


        // ==================================
        // 检查 HTTP 状态
        // ==================================

        if (!response.ok) {

            throw new Error(
                `删除失败：${response.status}`
            );
        }


        // ==================================
        // 获取返回结果
        // ==================================

        const data =
            await response.json();

        console.log(
            "删除结果:",
            data
        );


        // ==================================
        // 提示用户
        // ==================================

        alert(
            `文件「${filename}」删除成功`
        );


        // ==================================
        // 刷新文件列表
        // ==================================

        await loadDocuments();


    } catch (error) {

        console.error(
            "删除文件失败:",
            error
        );

        alert(
            "删除文件失败，请查看控制台"
        );
    }
}


// ==========================================
// 上传知识文件
// ==========================================

uploadButton.addEventListener(
    "click",
    async function () {

        const file =
            fileInput.files[0];

        if (!file) {

            alert(
                "请先选择一个文件"
            );

            return;
        }

        try {

            const formData =
                new FormData();

            formData.append(
                "file",
                file
            );


            // 调用上传接口
            const response =
                await fetch(
                    `${API_BASE_URL}/upload`,
                    {
                        method: "POST",
                        body: formData
                    }
                );


            if (!response.ok) {

                throw new Error(
                    `上传失败：${response.status}`
                );
            }


            const data =
                await response.json();


            console.log(
                "上传结果:",
                data
            );


            alert(
                `文件上传成功：${data.filename}`
            );


            // 清空文件选择
            fileInput.value = "";


            // 刷新文件列表
            await loadDocuments();


        } catch (error) {

            console.error(
                "文件上传失败:",
                error
            );

            alert(
                "文件上传失败，请查看控制台"
            );
        }
    }
);


// ==========================================
// RAG 问答
// ==========================================

sendButton.addEventListener(
    "click",
    async function () {

        const question =
            questionInput.value.trim();


        if (!question) {

            alert(
                "请输入问题"
            );

            return;
        }


        // 显示用户问题
        addMessage(
            question,
            "user"
        );


        // 清空输入框
        questionInput.value = "";


        // 防止重复发送
        sendButton.disabled = true;


        try {

            // ==================================
            // 调用 /chat
            // ==================================

            const response =
                await fetch(
                    `${API_BASE_URL}/chat`,
                    {
                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({
                            question: question
                        })
                    }
                );


            if (!response.ok) {

                throw new Error(
                    `问答请求失败：${response.status}`
                );
            }


            // 获取 RAG 返回结果
            const data =
                await response.json();


            console.log(
                "RAG回答:",
                data
            );


            // 显示 AI 回答
            addMessage(
                data.answer,
                "ai"
            );


            // 显示知识来源
            if (
                data.citations &&
                data.citations.length > 0
            ) {

                const citationText =
                    "知识来源：\n" +
                    data.citations.join(
                        "\n"
                    );

                addMessage(
                    citationText,
                    "ai"
                );
            }


        } catch (error) {

            console.error(
                "RAG问答失败:",
                error
            );


            addMessage(
                "抱歉，暂时无法回答这个问题。",
                "ai"
            );


        } finally {

            sendButton.disabled = false;
        }
    }
);


// ==========================================
// 页面初始化
// ==========================================

checkApi();

loadDocuments();