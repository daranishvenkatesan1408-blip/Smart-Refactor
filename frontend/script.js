function getFormData() {
    const file = document.getElementById("file").files[0];
    const code = document.getElementById("code").value;

    let formData = new FormData();

    if (file) formData.append("file", file);
    else formData.append("code", code);

    return formData;
}

async function analyze() {
    showLoading(true);

    const res = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        body: getFormData()
    });

    const data = await res.json();

    document.getElementById("issues").textContent =
        JSON.stringify(data.issues, null, 2);

    document.getElementById("count").textContent =
        data.issues.length;

    document.getElementById("original").textContent =
        document.getElementById("code").value;

    showLoading(false);
}

async function refactor() {
    showLoading(true);

    const res = await fetch("http://127.0.0.1:8000/refactor", {
        method: "POST",
        body: getFormData()
    });

    const data = await res.json();

    document.getElementById("issues").textContent =
        JSON.stringify(data.issues, null, 2);

    document.getElementById("output").textContent =
        data.refactored_code;

    document.getElementById("test").textContent =
        data.test_result;

    document.getElementById("score").textContent =
        data.score + "/100";

    document.getElementById("quality").textContent =
        JSON.stringify({
            readability: "Good",
            security: "Moderate",
            performance: "Good"
        }, null, 2);

    showLoading(false);
}

function copyCode() {
    navigator.clipboard.writeText(
        document.getElementById("output").textContent
    );
    alert("Copied!");
}

function downloadCode() {
    const blob = new Blob([document.getElementById("output").textContent]);
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "refactored_code.txt";
    a.click();
}

function toggleTheme() {
    document.body.classList.toggle("light");
    document.body.classList.toggle("dark");
}

function showLoading(state) {
    document.getElementById("loading").style.display =
        state ? "block" : "none";
}