// 生成题目
export async function generateQuestions(filters) {
  try {
    const response = await fetch(`http://127.0.0.1:5000/interview/generate_questions`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(filters),
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    const result = await response.json();

    // Flask 的业务错误通常返回 { code, message, data }
    if (result && typeof result.code !== "undefined" && result.code !== 200) {
      throw new Error(result.message || "后端业务处理失败");
    }

    const text = result?.data?.outputs?.text;
    if (!text || !Array.isArray(text.knowledgePoints)) {
      throw new Error("后端返回数据格式异常");
    }

    const questions = [];
    text.knowledgePoints.forEach((kp) => {
      (kp.questions || []).forEach((q) => {
        questions.push(q)
      });
    });

    return questions
  } catch (error) {
    console.error("Backend API Error:", error);
    const message = error?.message || "未知错误";
    throw new Error(message.startsWith("生成题目失败:") ? message : `生成题目失败: ${message}`);
  }
}