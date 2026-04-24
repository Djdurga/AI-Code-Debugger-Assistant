// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Tab Management
function switchTab(tabName) {
    // Hide all tabs
    const tabs = document.querySelectorAll('.tab-content');
    tabs.forEach(tab => tab.classList.remove('active'));
    
    // Remove active class from all nav links
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => link.classList.remove('active'));
    
    // Show selected tab
    const selectedTab = document.getElementById(tabName + '-tab');
    if (selectedTab) {
        selectedTab.classList.add('active');
    }
    
    // Add active class to clicked nav link
    event.target.classList.add('active');
}

// Show loading spinner
function showLoading() {
    document.getElementById('loading').style.display = 'flex';
}

// Hide loading spinner
function hideLoading() {
    document.getElementById('loading').style.display = 'none';
}

// Debug Code
async function debugCode() {
    const code = document.getElementById('debug-code').value;
    const language = document.getElementById('debug-language').value;
    
    if (!code.trim()) {
        alert('Please enter some code to debug');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/debug`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                code: code,
                language: language
            })
        });
        
        const result = await response.json();
        displayDebugResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Failed to connect to the server. Make sure the backend is running.');
    } finally {
        hideLoading();
    }
}

// Display Debug Results
function displayDebugResults(result) {
    const resultsDiv = document.getElementById('debug-results');
    resultsDiv.innerHTML = '';
    
    if (result.error) {
        resultsDiv.innerHTML = `<div class="result-card error"><div class="result-title">Error</div><div class="result-content">${result.error}</div></div>`;
        return;
    }
    
    let html = '';
    
    // Errors
    if (result.errors && result.errors.length > 0) {
        html += '<div class="result-card error"><div class="result-title">❌ Errors Found</div>';
        result.errors.forEach(error => {
            html += `<div class="result-content"><strong>Line ${error.line}:</strong> ${error.message}</div>`;
        });
        html += '</div>';
    } else {
        html += '<div class="result-card success"><div class="result-title">✅ No Errors Found</div></div>';
    }
    
    // Warnings
    if (result.warnings && result.warnings.length > 0) {
        html += '<div class="result-card warning"><div class="result-title">⚠️ Warnings</div>';
        result.warnings.forEach(warning => {
            html += `<div class="result-content"><strong>Line ${warning.line}:</strong> ${warning.message}</div>`;
        });
        html += '</div>';
    }
    
    // Suggestions
    if (result.suggestions && result.suggestions.length > 0) {
        html += '<div class="result-card"><div class="result-title">💡 Suggestions</div>';
        result.suggestions.forEach(suggestion => {
            html += `<div class="result-content">• ${suggestion.message || suggestion.type}</div>`;
        });
        html += '</div>';
    }
    
    // Code Metrics
    if (result.linesOfCode) {
        html += `<div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-label">Lines of Code</div>
                        <div class="metric-value">${result.linesOfCode}</div>
                    </div>
                 </div>`;
    }
    
    resultsDiv.innerHTML = html;
}

// Analyze Code
async function analyzeCode() {
    const code = document.getElementById('analyze-code').value;
    const language = document.getElementById('analyze-language').value;
    
    if (!code.trim()) {
        alert('Please enter some code to analyze');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                code: code,
                language: language
            })
        });
        
        const result = await response.json();
        displayAnalysisResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Failed to connect to the server. Make sure the backend is running.');
    } finally {
        hideLoading();
    }
}

// Display Analysis Results
function displayAnalysisResults(result) {
    const resultsDiv = document.getElementById('analyze-results');
    resultsDiv.innerHTML = '';
    
    if (result.error) {
        resultsDiv.innerHTML = `<div class="result-card error"><div class="result-title">Error</div><div class="result-content">${result.error}</div></div>`;
        return;
    }
    
    let html = '';
    
    // Quality Score
    const score = result.quality_score || 0;
    const scoreColor = score >= 80 ? '#28a745' : score >= 60 ? '#ffc107' : '#dc3545';
    html += `<div class="quality-score" style="background: linear-gradient(135deg, ${scoreColor}33 0%, ${scoreColor}66 100%);">
                <div class="score-circle">${score}</div>
                <div style="font-size: 1.2em; font-weight: 600;">Code Quality Score</div>
             </div>`;
    
    // Metrics
    if (result.metrics) {
        html += '<div class="metrics-grid">';
        const metrics = result.metrics;
        
        if (metrics.total_lines !== undefined) {
            html += `<div class="metric-card">
                        <div class="metric-label">Total Lines</div>
                        <div class="metric-value">${metrics.total_lines}</div>
                     </div>`;
        }
        
        if (metrics.code_lines !== undefined) {
            html += `<div class="metric-card">
                        <div class="metric-label">Code Lines</div>
                        <div class="metric-value">${metrics.code_lines}</div>
                     </div>`;
        }
        
        if (metrics.functions_count !== undefined) {
            html += `<div class="metric-card">
                        <div class="metric-label">Functions</div>
                        <div class="metric-value">${metrics.functions_count}</div>
                     </div>`;
        }
        
        if (metrics.classes_count !== undefined) {
            html += `<div class="metric-card">
                        <div class="metric-label">Classes</div>
                        <div class="metric-value">${metrics.classes_count}</div>
                     </div>`;
        }
        
        if (metrics.max_nesting_depth !== undefined) {
            html += `<div class="metric-card">
                        <div class="metric-label">Max Nesting</div>
                        <div class="metric-value">${metrics.max_nesting_depth}</div>
                     </div>`;
        }
        
        html += '</div>';
    }
    
    // Complexity
    if (result.complexity) {
        html += `<div class="result-card">
                    <div class="result-title">Cyclomatic Complexity</div>
                    <div class="result-content">Complexity Score: ${result.complexity}</div>
                 </div>`;
    }
    
    // Issues
    if (result.issues && result.issues.length > 0) {
        html += '<div class="result-card warning"><div class="result-title">📌 Issues Found</div>';
        result.issues.forEach(issue => {
            html += `<div class="result-content"><strong>${issue.type}:</strong> ${issue.message}</div>`;
        });
        html += '</div>';
    } else {
        html += '<div class="result-card success"><div class="result-title">✅ No Issues Found</div></div>';
    }
    
    // Suggestions
    if (result.suggestions && result.suggestions.length > 0) {
        html += '<div class="result-card"><div class="result-title">💡 Suggestions</div>';
        result.suggestions.forEach(suggestion => {
            html += `<div class="result-content">• ${suggestion.message}</div>`;
        });
        html += '</div>';
    }
    
    resultsDiv.innerHTML = html;
}

// Format Code
async function formatCode() {
    const code = document.getElementById('format-code').value;
    const language = document.getElementById('format-language').value;
    
    if (!code.trim()) {
        alert('Please enter some code to format');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/format`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                code: code,
                language: language
            })
        });
        
        const result = await response.json();
        displayFormatResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Failed to connect to the server. Make sure the backend is running.');
    } finally {
        hideLoading();
    }
}

// Display Format Results
function displayFormatResults(result) {
    const resultsDiv = document.getElementById('format-results');
    resultsDiv.innerHTML = '';
    
    if (result.error) {
        resultsDiv.innerHTML = `<div class="result-card error"><div class="result-title">Error</div><div class="result-content">${result.error}</div></div>`;
        return;
    }
    
    let html = `<div class="result-card success">
                    <div class="result-title">✅ Code Formatted Successfully</div>
                    <div class="result-content">Changes made: ${result.changes_made || 0}</div>
                 </div>`;
    
    html += `<div class="result-card">
                <div class="result-title">Formatted Code</div>
                <div class="code-block">${escapeHtml(result.formatted_code)}</div>
             </div>`;
    
    // Copy button
    html += `<button class="btn btn-primary" onclick="copyToClipboard('${result.formatted_code.replace(/'/g, "\\'")}')">📋 Copy Formatted Code</button>`;
    
    resultsDiv.innerHTML = html;
}

// Suggest Fix
async function suggestFix() {
    const errorMsg = document.getElementById('error-message').value;
    const code = document.getElementById('suggest-code').value;
    const language = document.getElementById('suggest-language').value;
    
    if (!errorMsg.trim()) {
        alert('Please enter an error message');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/suggest-fix`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                error: errorMsg,
                code: code,
                language: language
            })
        });
        
        const result = await response.json();
        displayFixSuggestions(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Failed to connect to the server. Make sure the backend is running.');
    } finally {
        hideLoading();
    }
}

// Display Fix Suggestions
function displayFixSuggestions(result) {
    const resultsDiv = document.getElementById('suggest-results');
    resultsDiv.innerHTML = '';
    
    if (result.error) {
        resultsDiv.innerHTML = `<div class="result-card error"><div class="result-title">Error</div><div class="result-content">${result.error}</div></div>`;
        return;
    }
    
    let html = '';
    
    if (result.fixes && result.fixes.length > 0) {
        result.fixes.forEach(fix => {
            html += `<div class="result-card">
                        <div class="result-title">${fix.error}</div>
                        <div class="result-content">
                            <strong>Cause:</strong> ${fix.cause}<br><br>
                            <strong>Solution:</strong> ${fix.solution}<br><br>
                            <strong>Example:</strong>
                            <div class="code-block">${escapeHtml(fix.example)}</div>
                        </div>
                     </div>`;
        });
    } else {
        html = '<div class="result-card"><div class="result-title">No specific fixes found</div><div class="result-content">Please check documentation or search online for this error.</div></div>';
    }
    
    resultsDiv.innerHTML = html;
}

// Display Error
function displayError(message) {
    alert('Error: ' + message);
}

// Copy to Clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert('Code copied to clipboard!');
    }).catch(err => {
        console.error('Failed to copy:', err);
    });
}

// Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    console.log('AI Code Debugger Assistant loaded');
    checkAIStatus();
});

// Check AI Provider Status
async function checkAIStatus() {
    try {
        const response = await fetch(`${API_BASE_URL}/ai-status`);
        const status = await response.json();
        displayAIStatus(status);
    } catch (error) {
        console.error('Could not check AI status:', error);
    }
}

// Display AI Status
function displayAIStatus(status) {
    const statusDiv = document.getElementById('ai-providers-status');
    if (!statusDiv) return;
    
    let html = '<div style="font-size: 0.9em;">';
    for (const [provider, info] of Object.entries(status.providers || {})) {
        const available = info.available ? '✅' : '❌';
        html += `<p>${available} ${info.name}: ${info.available ? 'Ready' : 'Not configured'}</p>`;
    }
    html += '<p><small>📝 Set API keys in .env file to enable cloud AI services</small></p>';
    html += '</div>';
    
    statusDiv.innerHTML = html;
}

// Run Code in Sandbox
async function runCode() {
    const code = document.getElementById('run-code').value;
    const language = document.getElementById('run-language').value;
    
    if (!code.trim()) {
        alert('Please enter code to execute');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/run`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code, language })
        });
        
        const result = await response.json();
        displayRunResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Failed to execute code');
    } finally {
        hideLoading();
    }
}

// Display Run Results
function displayRunResults(result) {
    const resultsDiv = document.getElementById('run-results');
    resultsDiv.innerHTML = '';
    
    if (!result.success) {
        resultsDiv.innerHTML = `<div class="result-card error">
                    <div class="result-title">❌ Execution Failed</div>
                    <div class="result-content">${escapeHtml(result.error)}</div>
                 </div>`;
        return;
    }
    
    let html = '<div class="result-card success"><div class="result-title">✅ Code Executed Successfully</div></div>';
    
    if (result.output) {
        html += `<div class="result-card">
                    <div class="result-title">📤 Output</div>
                    <div class="code-block">${escapeHtml(result.output)}</div>
                 </div>`;
    }
    
    if (result.error) {
        html += `<div class="result-card warning">
                    <div class="result-title">⚠️ Errors</div>
                    <div class="code-block">${escapeHtml(result.error)}</div>
                 </div>`;
    }
    
    resultsDiv.innerHTML = html;
}

// Multi-Agent Analysis
async function runMultiAgentAnalysis() {
    const code = document.getElementById('agent-code').value;
    const language = document.getElementById('agent-language').value;
    
    if (!code.trim()) {
        alert('Please enter code to analyze');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/multi-agent-analysis`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code, language })
        });
        
        const result = await response.json();
        displayMultiAgentResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Multi-agent analysis failed');
    } finally {
        hideLoading();
    }
}

// Detect Bugs
async function detectBugs() {
    const code = document.getElementById('agent-code').value;
    const language = document.getElementById('agent-language').value;
    
    if (!code.trim()) {
        alert('Please enter code');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/detect-bugs`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code, language })
        });
        
        const result = await response.json();
        displayBugResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Bug detection failed');
    } finally {
        hideLoading();
    }
}

// Generate Fixes
async function generateFixes() {
    const code = document.getElementById('agent-code').value;
    const language = document.getElementById('agent-language').value;
    
    if (!code.trim()) {
        alert('Please enter code');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/generate-fixes`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code, language })
        });
        
        const result = await response.json();
        displayFixResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Fix generation failed');
    } finally {
        hideLoading();
    }
}

// Explain Code
async function explainCode() {
    const code = document.getElementById('agent-code').value;
    const language = document.getElementById('agent-language').value;
    
    if (!code.trim()) {
        alert('Please enter code');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/explain-code`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code, language })
        });
        
        const result = await response.json();
        displayExplanationResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('Code explanation failed');
    } finally {
        hideLoading();
    }
}

// Display Multi-Agent Results
function displayMultiAgentResults(result) {
    const resultsDiv = document.getElementById('agent-results');
    resultsDiv.innerHTML = '';
    
    let html = '';
    
    // Bugs
    if (result.bugs_detected > 0) {
        html += `<div class="result-card error">
                    <div class="result-title">🐛 ${result.bugs_detected} Bugs Detected</div>`;
        result.bugs.forEach(bug => {
            html += `<div class="result-content">
                        <strong>${bug.type} (${bug.severity})</strong> - Line ${bug.line}<br>
                        ${bug.message}
                     </div>`;
        });
        html += '</div>';
    }
    
    // Fixes
    if (result.fixes_available > 0) {
        html += `<div class="result-card success">
                    <div class="result-title">🔧 ${result.fixes_available} Fixes Available</div>`;
        result.fixes.forEach(fix => {
            html += `<div class="result-content">
                        <strong>Line ${fix.line}:</strong> ${fix.explanation}
                        <div class="code-block">
                            <span style="color: red;">- ${escapeHtml(fix.original)}</span><br>
                            <span style="color: green;">+ ${escapeHtml(fix.fixed)}</span>
                        </div>
                     </div>`;
        });
        html += '</div>';
    }
    
    // Fixed Code
    html += `<div class="result-card">
                <div class="result-title">📝 Fixed Code</div>
                <div class="code-block">${escapeHtml(result.fixed_code)}</div>
                <button class="btn btn-primary" style="margin-top: 10px;" onclick="copyToClipboard('${result.fixed_code.replace(/'/g, "\\'")}')">
                    📋 Copy Fixed Code
                </button>
             </div>`;
    
    resultsDiv.innerHTML = html;
}

// Display Bug Results
function displayBugResults(result) {
    const resultsDiv = document.getElementById('agent-results');
    resultsDiv.innerHTML = '';
    
    if (result.bugs_found === 0) {
        resultsDiv.innerHTML = '<div class="result-card success"><div class="result-title">✅ No Bugs Found</div></div>';
        return;
    }
    
    let html = `<div class="result-card error">
                    <div class="result-title">🐛 ${result.bugs_found} Bugs Detected</div>`;
    
    result.bugs.forEach(bug => {
        html += `<div class="result-content" style="margin-bottom: 15px;">
                    <strong>${bug.type}</strong> (${bug.severity.toUpperCase()}) - Line ${bug.line}<br>
                    <em>${bug.message}</em><br>
                    <div style="margin-top: 5px; padding: 5px; background: #f5f5f5;">
                        ${escapeHtml(bug.code)}<br>
                        💡 ${bug.suggestion}
                    </div>
                 </div>`;
    });
    
    html += '</div>';
    resultsDiv.innerHTML = html;
}

// Display Fix Results
function displayFixResults(result) {
    const resultsDiv = document.getElementById('agent-results');
    resultsDiv.innerHTML = '';
    
    let html = '';
    
    if (result.fixes_available === 0) {
        html = '<div class="result-card"><div class="result-title">ℹ️ No fixes available</div></div>';
    } else {
        html += `<div class="result-card success">
                    <div class="result-title">🔧 ${result.fixes_available} Fixes Generated</div>`;
        
        result.fixes.forEach((fix, idx) => {
            html += `<div class="result-content" style="margin-bottom: 15px;">
                        <strong>Fix ${idx + 1}: ${fix.bug_type}</strong><br>
                        ${fix.explanation}<br>
                        <div class="code-block" style="margin-top: 10px;">
                            <div style="color: #c0392b; margin-bottom: 5px;">Before:</div>
                            <div style="background: #fadbd8; padding: 5px; margin-bottom: 10px;">${escapeHtml(fix.original)}</div>
                            <div style="color: #27ae60; margin-bottom: 5px;">After:</div>
                            <div style="background: #d5f4e6; padding: 5px;">${escapeHtml(fix.fixed)}</div>
                        </div>
                     </div>`;
        });
        
        html += '</div>';
    }
    
    html += `<div class="result-card">
                <div class="result-title">📝 Fixed Code</div>
                <div class="code-block">${escapeHtml(result.fixed_code)}</div>
                <button class="btn btn-primary" style="margin-top: 10px;" onclick="copyToClipboard('${result.fixed_code.replace(/'/g, "\\'")}')">
                    📋 Copy Code
                </button>
             </div>`;
    
    resultsDiv.innerHTML = html;
}

// Display Explanation Results
function displayExplanationResults(result) {
    const resultsDiv = document.getElementById('agent-results');
    resultsDiv.innerHTML = '';
    
    let html = '<div class="result-card"><div class="result-title">📚 Code Explanation</div>';
    
    html += `<div class="result-content">
                <strong>Summary:</strong><br>
                ${result.summary}<br><br>`;
    
    if (result.functions && result.functions.length > 0) {
        html += '<strong>Functions:</strong><br>';
        result.functions.forEach(fn => {
            html += `• ${fn.name}(${fn.parameters})<br>`;
        });
        html += '<br>';
    }
    
    if (result.logic_flow && result.logic_flow.length > 0) {
        html += '<strong>Logic Flow:</strong><br>';
        result.logic_flow.forEach(line => {
            html += `• ${line}<br>`;
        });
        html += '<br>';
    }
    
    if (result.complexity) {
        html += `<strong>Complexity: ${result.complexity.difficulty}</strong> (Score: ${result.complexity.cyclomatic_complexity})<br>
                Maintainability: ${result.complexity.maintainability || 'Good'}<br><br>`;
    }
    
    if (result.suggestions && result.suggestions.length > 0) {
        html += '<strong>💡 Suggestions:</strong><br>';
        result.suggestions.forEach(sugg => {
            html += `• ${sugg}<br>`;
        });
    }
    
    html += '</div></div>';
    resultsDiv.innerHTML = html;
}

// AI Analysis
async function aiAnalyzeCode() {
    const code = document.getElementById('ai-code').value;
    const language = document.getElementById('ai-language').value;
    const provider = document.getElementById('ai-provider').value;
    
    if (!code.trim()) {
        alert('Please enter code');
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/ai-analyze`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code, language, provider })
        });
        
        const result = await response.json();
        displayAIResults(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('AI analysis failed');
    } finally {
        hideLoading();
    }
}

// Display AI Results
function displayAIResults(result) {
    const resultsDiv = document.getElementById('ai-results');
    resultsDiv.innerHTML = '';
    
    let html = `<div class="result-card">
                    <div class="result-title">🧠 ${result.provider} Analysis</div>
                    <div class="result-content">`;
    
    if (result.status) {
        html += `<p style="color: #e67e22; font-weight: bold;">⚠️ ${result.status}</p>
                 <p>${result.message}</p>
                 <p><small>${result.instructions}</small></p>`;
    } else if (result.analysis) {
        html += `<p>${result.analysis}</p>`;
        
        if (result.quality_score !== undefined) {
            html += `<p><strong>Quality Score:</strong> ${result.quality_score}/100</p>`;
        }
        
        if (result.patterns) {
            html += `<p><strong>Patterns:</strong> ${result.patterns.join(', ')}</p>`;
        }
        
        if (result.complexity) {
            html += `<p><strong>Complexity:</strong> ${result.complexity}</p>`;
        }
    }
    
    html += `</div></div>`;
    resultsDiv.innerHTML = html;
}
