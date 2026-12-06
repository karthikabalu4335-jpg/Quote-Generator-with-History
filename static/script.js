const quoteText = document.getElementById("quote-text");
const quoteAuthor = document.getElementById("quote-author");
const newQuoteButton = document.getElementById("new-quote-btn");
const statusMessage = document.getElementById("status-message");
const historyList = document.getElementById("history-list");
const historyCount = document.getElementById("history-count");

async function loadHistory() {
    try {
        const response = await fetch("/api/history");
        if (!response.ok) throw new Error("Could not load history.");

        const history = await response.json();
        historyList.innerHTML = "";
        historyCount.textContent = `${history.length} saved`;

        if (history.length === 0) {
            historyList.innerHTML = '<p class="empty-state">Your saved quotes will appear here.</p>';
            return;
        }

        history.forEach((item) => {
            const card = document.createElement("article");
            card.className = "history-item";

            const text = document.createElement("p");
            text.textContent = `“${item.quote}”`;

            const meta = document.createElement("div");
            meta.className = "history-meta";

            const author = document.createElement("span");
            author.textContent = `— ${item.author}`;

            const date = document.createElement("time");
            date.textContent = item.saved_at;

            meta.append(author, date);
            card.append(text, meta);
            historyList.appendChild(card);
        });
    } catch (error) {
        historyList.innerHTML = '<p class="empty-state">Could not load quote history. Please refresh the page.</p>';
    }
}

async function getNewQuote() {
    newQuoteButton.disabled = true;
    newQuoteButton.textContent = "Loading...";
    statusMessage.textContent = "";

    try {
        const response = await fetch("/api/quote");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to get a quote.");
        }

        quoteText.textContent = `“${data.quote}”`;
        quoteAuthor.textContent = `— ${data.author}`;
        await loadHistory();
    } catch (error) {
        statusMessage.textContent = error.message;
    } finally {
        newQuoteButton.disabled = false;
        newQuoteButton.innerHTML = '<span class="button-icon">✦</span> New Quote';
    }
}

newQuoteButton.addEventListener("click", getNewQuote);
loadHistory();
