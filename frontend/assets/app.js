
(() => {
    const $ = id => document.getElementById(id);

    const HISTORY_KEY = "safeclick.scanHistory.v2";

    // Render backend API
    const API_BASE_URL = "https://safeclick-8p29.onrender.com";

    const colors = {
        low: "#9bc8a8",
        medium: "#e7c17e",
        high: "#dc956d",
        critical: "#d87970"
    };

    let latestResult = null;

    function escapeHTML(value = "") {
        return String(value).replace(/[&<>"']/g, c => ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        })[c]);
    }

    function getHistory() {
        try {
            return JSON.parse(
                localStorage.getItem(HISTORY_KEY) || "[]"
            );
        } catch {
            return [];
        }
    }

    function saveHistory(items) {
        localStorage.setItem(
            HISTORY_KEY,
            JSON.stringify(items.slice(0, 40))
        );
    }

    function toast(message) {
        const el = $("toast");
        if (!el) return;

        el.textContent = message;
        el.classList.add("show");

        setTimeout(() => el.classList.remove("show"), 2500);
    }

    function showPage(name) {
        document.querySelectorAll(".page").forEach(page => {
            page.classList.toggle(
                "active",
                page.id === name
            );
        });

        document.querySelectorAll(".nav-item").forEach(button => {
            button.classList.toggle(
                "active",
                button.dataset.target === name
            );
        });

        if (name === "history") renderHistory();

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });
    }

    document.querySelectorAll(".nav-item").forEach(button => {
        button.addEventListener("click", () => {
            showPage(button.dataset.target);
        });
    });

    function showError(message) {
        const el = $("error-message");
        el.textContent = message;
        el.hidden = false;
    }

    // ANALYSE MESSAGE OR LINK

    $("scan-button").addEventListener("click", scan);

    async function scan() {
        const text = $("message-input").value.trim();

        $("error-message").hidden = true;

        if (!text) {
            showError(
                "Please paste a message or website link to analyse."
            );
            return;
        }

        // Detect URLs within the message.
        const urlPattern = /https?:\/\/[^\s<>"']+/gi;
        const detectedUrls = text.match(urlPattern) || [];

        const url = detectedUrls.length
            ? detectedUrls[0].replace(/[.,!?;:)\]}]+$/, "")
            : null;

        const button = $("scan-button");

        button.disabled = true;
        button.textContent = "Analysing securely...";

        try {
            // Send request directly to Render backend.
            const response = await fetch(
                `${API_BASE_URL}/api/analyze`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        text: text,
                        url: url,

                        options: {
                            use_ai: true
                        }
                    })
                }
            );

            const data = await response.json().catch(() => ({}));

            if (!response.ok) {
                throw new Error(
                    data?.error?.message ||
                    data?.detail ||
                    "Analysis failed. Please try again."
                );
            }

            latestResult = {
                ...data,
                submittedText: text,
                submittedUrl: url,
                createdAt: new Date().toISOString()
            };

            renderResult(latestResult);

            const items = getHistory();
            items.unshift(latestResult);
            saveHistory(items);

            showPage("report");

        } catch (error) {
            console.error("SafeClick analysis error:", error);

            showError(
                error.message ||
                "Unable to connect to SafeClick."
            );

        } finally {
            button.disabled = false;
            button.innerHTML =
                'Analyse safely <span>↗</span>';
        }
    }

    // DISPLAY ANALYSIS

    function renderResult(result) {
        const score = Math.max(
            0,
            Math.min(100, Number(result.score) || 0)
        );

        const category = result.category || "low";
        const color = colors[category] || colors.low;

        const ai = result.ai_assessment;
        const indicators = result.indicators || [];
        const aiFindings = ai?.findings || [];

        $("stat-score").innerHTML =
            `${score}<span>/100</span>`;

        $("stat-level").textContent =
            category.toUpperCase();

        $("stat-level").style.color = color;

        $("stat-signals").textContent =
            indicators.length + aiFindings.length;

        $("stat-confidence").textContent =
            ai ? `${ai.confidence || 0}%` : "N/A";

        $("score-value").textContent = score;

        $("score-ring").style.background =
            `conic-gradient(${color} ${score * 3.6}deg,rgba(255,255,255,.1) ${score * 3.6}deg)`;

        $("risk-badge").textContent =
            category.toUpperCase() + " RISK";

        $("risk-badge").style.color = color;
        $("risk-badge").style.background = color + "20";

        const titles = {
            low: "No strong warning signs found",
            medium: "Some warning signs need attention",
            high: "Potential scam indicators detected",
            critical: "Strong scam pattern detected"
        };

        $("result-title").textContent =
            titles[category] || "Analysis complete";

        $("result-summary").textContent =
            ai?.summary ||
            "Review the security indicators below before taking action.";

        $("ai-result-label").textContent = ai
            ? "AI contextual assessment + security rules"
            : "Security rule checks";

        $("indicator-count").textContent =
            `${indicators.length + aiFindings.length} indicators`;

        $("donut-score").textContent = score;

        $("risk-donut").style.background =
            `conic-gradient(${color} 0 ${score}%,rgba(255,255,255,.10) ${score}% 100%)`;

        $("legend-low").textContent =
            category === "low" ? "●" : "—";

        $("legend-medium").textContent =
            category === "medium" ? "●" : "—";

        $("legend-high").textContent =
            category === "high" ? "●" : "—";

        $("legend-critical").textContent =
            category === "critical" ? "●" : "—";

        // Findings

        const findings = [
            ...indicators.map(item => ({
                title: item.title,
                evidence: item.evidence,
                explanation: item.explanation,
                severity: item.contribution >= 20
                    ? "high"
                    : item.contribution >= 10
                        ? "medium"
                        : "low"
            })),
            ...aiFindings
        ];

        $("findings-list").innerHTML = findings.length
            ? findings.map(item => `
                <article class="finding">
                    <div class="finding-top">
                        <strong>${escapeHTML(item.title)}</strong>

                        <span class="severity">
                            ${escapeHTML(item.severity || "signal")}
                        </span>
                    </div>

                    <p>
                        ${escapeHTML(
                            item.explanation ||
                            "Potential warning indicator detected."
                        )}
                    </p>

                    ${item.evidence
                        ? `<blockquote>${escapeHTML(item.evidence)}</blockquote>`
                        : ""}
                </article>
            `).join("")
            : '<div class="empty-state">No specific warning indicators were found.</div>';

        // Flagged keywords from actual evidence

        const evidenceText = [
            ...indicators.map(x =>
                `${x.title || ""} ${x.evidence || ""}`
            ),
            ...aiFindings.map(x =>
                `${x.title || ""} ${x.evidence || ""}`
            )
        ].join(" ");

        const stopWords = new Set([
            "potential", "indicator", "detected",
            "message", "warning", "found",
            "this", "that", "with", "from",
            "your", "have", "could"
        ]);

        const words = [
            ...new Set(
                (evidenceText.match(/\b[\w-]{4,}\b/g) || [])
                    .map(word => word.toLowerCase())
                    .filter(word => !stopWords.has(word))
            )
        ].slice(0, 20);

        $("keywords-list").innerHTML = words.length
            ? words.map(word =>
                `<span class="keyword">${escapeHTML(word)}</span>`
            ).join("")
            : '<span class="empty-state">No keywords flagged.</span>';

        // Recommendations

        const recommendations = result.recommendations || [];

        $("recommendations-list").innerHTML =
            recommendations.length
                ? recommendations.map(item =>
                    `<li>${escapeHTML(item)}</li>`
                ).join("")
                : `
                    <li>Verify the sender independently.</li>
                    <li>Never share passwords, PINs or OTPs.</li>
                `;

        $("threat-category").textContent =
            (ai?.threat_category || category).replaceAll("_", " ");

        $("analysis-method").textContent = ai
            ? "AI contextual assessment + local security rules"
            : "Local security rule checks";

        $("detector-version").textContent =
            result.metadata?.detector_version || "Not provided";

        $("ai-explanation").hidden = !ai;

        if (ai) {
            $("ai-summary").textContent =
                ai.summary || "No additional AI explanation.";

            $("ai-meta").textContent =
                `Threat category: ${ai.threat_category || "unknown"} · Confidence: ${ai.confidence || 0}%`;
        }
    }

    // NEW SCAN

    $("new-scan-button").addEventListener("click", () => {
        $("message-input").value = "";
        $("error-message").hidden = true;

        showPage("home");
        $("message-input").focus();
    });

    // COPY REPORT

    $("copy-result").addEventListener("click", async () => {
        if (!latestResult) return;

        const r = latestResult;

        const summary = [
            `SafeClick: ${(r.category || "low").toUpperCase()} risk (${r.score}/100)`,
            r.ai_assessment?.summary || "",
            "",
            "Warning signs:",
            ...(r.indicators || []).map(x =>
                `- ${x.title}: ${x.explanation}`
            ),
            "",
            "Recommendations:",
            ...(r.recommendations || []).map(x => `- ${x}`)
        ].join("\n");

        try {
            await navigator.clipboard.writeText(summary);
            toast("Scan summary copied.");
        } catch {
            toast("Clipboard access unavailable.");
        }
    });

    // SCAN HISTORY

    function renderHistory() {
        const items = getHistory();

        const counts = {
            low: 0,
            medium: 0,
            high: 0,
            critical: 0
        };

        items.forEach(item => {
            if (counts[item.category] !== undefined) {
                counts[item.category]++;
            }
        });

        $("history-list").innerHTML = items.length
            ? items.map((item, index) => `
                <div class="history-item">
                    <i class="history-dot"
                       style="background:${colors[item.category] || colors.low}">
                    </i>

                    <div class="history-content">
                        <strong>
                            ${escapeHTML(
                                (item.submittedText ||
                                 item.submittedUrl ||
                                 "Scan").slice(0, 100)
                            )}
                        </strong>

                        <small>
                            ${new Date(item.createdAt).toLocaleString()}
                            · ${(item.category || "low").toUpperCase()} risk
                        </small>
                    </div>

                    <span class="history-score">
                        ${Number(item.score) || 0}/100
                    </span>

                    <button class="text-button history-open"
                            data-index="${index}">
                        View
                    </button>
                </div>
            `).join("")
            : '<div class="empty-state">No scans yet.</div>';

        document.querySelectorAll(".history-open").forEach(button => {
            button.addEventListener("click", () => {
                latestResult = items[Number(button.dataset.index)];
                renderResult(latestResult);
                showPage("report");
            });
        });

        const total = items.length;

        const segments = Object.entries(counts)
            .filter(([, count]) => count > 0)
            .map(([key, count]) =>
                `${colors[key]} ${count / total * 100}%`
            )
            .join(",");

        $("history-pie").style.background = total
            ? `conic-gradient(${segments})`
            : "transparent";

        $("history-pie").textContent =
            total ? `${total} saved scans` : "No data";

        const max = Math.max(1, ...Object.values(counts));

        $("history-bars").innerHTML =
            Object.entries(counts).map(([key, count]) => `
                <div class="history-bar">
                    <span>${key}</span>

                    <div class="history-track">
                        <div class="history-fill"
                             style="width:${count / max * 100}%;background:${colors[key]}">
                        </div>
                    </div>

                    <b>${count}</b>
                </div>
            `).join("");
    }

    $("clear-history").addEventListener("click", () => {
        if (confirm("Clear scan history saved in this browser?")) {
            saveHistory([]);
            renderHistory();
            toast("Local history cleared.");
        }
    });

    // SUBTLE HOVER TILT

    if (window.matchMedia("(pointer:fine)").matches) {
        document.querySelectorAll(".glass").forEach(card => {
            card.addEventListener("mousemove", event => {
                if (window.innerWidth < 850) return;

                const rect = card.getBoundingClientRect();

                const x =
                    (event.clientX - rect.left) / rect.width - 0.5;

                const y =
                    (event.clientY - rect.top) / rect.height - 0.5;

                card.style.transform =
                    `perspective(1000px) translateY(-3px) rotateX(${-y * 1.4}deg) rotateY(${x * 1.4}deg)`;
            });

            card.addEventListener("mouseleave", () => {
                card.style.transform = "";
            });
        });
    }

})();
