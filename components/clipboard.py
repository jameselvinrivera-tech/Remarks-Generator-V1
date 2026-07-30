"""
clipboard.py

Copy generated remarks to the clipboard.
"""

import json
import streamlit as st
import streamlit.components.v1 as components


def copy_button(text: str):

    if not text:
        return

    # Escape the text safely for JavaScript
    safe_text = json.dumps(text)

    components.html(
        f"""
        <div style="margin-top:10px;">
            <button
                onclick="copyRemarks()"
                style="
                    width:100%;
                    background:#0E7AFE;
                    color:white;
                    border:none;
                    padding:12px;
                    border-radius:8px;
                    font-size:15px;
                    font-weight:600;
                    cursor:pointer;
                ">
                📋 Copy Remarks
            </button>
        </div>

        <script>

        async function copyRemarks(){{
            try{{
                await navigator.clipboard.writeText({safe_text});

                const btn = document.querySelector("button");

                btn.innerHTML = "✅ Copied!";
                btn.style.background = "#28A745";

                setTimeout(function(){{
                    btn.innerHTML = "📋 Copy Remarks";
                    btn.style.background = "#0E7AFE";
                }},2000);

            }}
            catch(err){{
                alert("Unable to copy.");
            }}
        }}

        </script>
        """,
        height=65,
    )