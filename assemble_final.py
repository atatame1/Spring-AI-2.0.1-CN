#!/usr/bin/env python3
"""
Assemble ALL pages into final HTML with collapsible nav, Chinese titles, prev/next.
"""
import os
import re

DOC_DIR = os.path.dirname(os.path.abspath(__file__))
TRANSLATED_DIR = os.path.join(DOC_DIR, 'translated')
RAW_DIR = os.path.join(DOC_DIR, 'raw')

with open(os.path.join(DOC_DIR, 'template.html'), 'r', encoding='utf-8') as f:
    TEMPLATE = f.read()

# Hierarchical nav structure: (output_filename, chinese_title, children)
# None as output_filename = group header (no link)
NAV_TREE = [
    ("index.html", "API 概览", None),
    ("chatclient.html", "Chat Client API", [
        ("advisors.html", "Advisors", [
            ("advisors-recursive.html", "递归 Advisors", None),
        ]),
    ]),
    ("prompt.html", "Prompts", None),
    ("structured-output.html", "Structured Output", [
        ("structured-output_validation.html", "Schema 验证与自修正", None),
        ("structured-output_native.html", "Provider 原生 Structured Output", None),
        ("structured-output_converters.html", "Output Converters", None),
    ]),
    ("multimodality.html", "多模态", None),
    # Models group
    (None, "模型", [
        ("chatmodel.html", "聊天模型", [
            ("chat_comparison.html", "模型对比", None),
            ("chat_bedrock-converse.html", "Amazon Bedrock", None),
            ("chat_anthropic-chat.html", "Anthropic", None),
            ("chat_azure-openai-chat.html", "Azure OpenAI", None),
            ("chat_deepseek-chat.html", "DeepSeek", None),
            ("chat_dmr-chat.html", "Docker Model Runner", None),
            ("chat_google-genai-chat.html", "Google GenAI", None),
            ("chat_groq-chat.html", "Groq", None),
            ("chat_mistralai-chat.html", "Mistral AI", None),
            ("chat_minimax-chat.html", "MiniMax", None),
            ("chat_nvidia-chat.html", "NVIDIA", None),
            ("chat_ollama-chat.html", "Ollama", None),
            ("chat_perplexity-chat.html", "Perplexity AI", None),
            ("chat_oci-genai-chat.html", "OCI GenAI", None),
            ("chat_openai-chat.html", "OpenAI", None),
        ]),
        ("embeddings.html", "Embedding 模型", [
            ("bedrock.html", "Amazon Bedrock", [
                ("embeddings_bedrock-cohere-embedding.html", "Cohere", None),
                ("embeddings_bedrock-titan-embedding.html", "Titan", None),
            ]),
            ("embeddings_azure-openai-embeddings.html", "Azure OpenAI", None),
            ("embeddings_google-genai-embeddings-text.html", "Google GenAI", None),
            ("embeddings_mistralai-embeddings.html", "Mistral AI", None),
            ("embeddings_oci-genai-embeddings.html", "OCI GenAI", None),
            ("embeddings_ollama-embeddings.html", "Ollama", None),
            ("embeddings_onnx.html", "ONNX Transformers", None),
            ("embeddings_openai-embeddings.html", "OpenAI", None),
            ("embeddings_postgresml-embeddings.html", "PostgresML", None),
            (None, "VertexAI", [
                ("embeddings_vertexai-embeddings-text.html", "Text Embedding", None),
                ("embeddings_vertexai-embeddings-multimodal.html", "Multimodal Embedding", None),
            ]),
        ]),
        ("imageclient.html", "图像模型", [
            ("image_azure-openai-image.html", "Azure OpenAI", None),
            ("image_openai-image.html", "OpenAI", None),
            ("image_stabilityai-image.html", "Stability", None),
            ("image_google-genai-image.html", "Google GenAI", None),
        ]),
        ("audio.html", "音频模型", [
            ("audio_transcriptions.html", "语音转录 API", [
                ("audio_transcriptions_azure-openai-transcriptions.html", "Azure OpenAI", None),
                ("audio_transcriptions_openai-transcriptions.html", "OpenAI", None),
            ]),
            ("audio_speech.html", "文本转语音 API", [
                ("audio_speech_openai-speech.html", "OpenAI", None),
                ("audio_speech_elevenlabs-speech.html", "ElevenLabs", None),
            ]),
        ]),
        ("moderation.html", "内容审核模型", [
            ("moderation_openai-moderation.html", "OpenAI", None),
            ("moderation_mistral-ai-moderation.html", "Mistral AI", None),
        ]),
    ]),
    ("chat-memory.html", "对话记忆", None),
    ("tools.html", "工具调用", [
        ("tools_tool-calling-advisor.html", "ToolCallingAdvisor", None),
        ("tools_tool-search-tool.html", "Tool Search Tool", None),
        ("tools_chatmodel-tool-calling.html", "ChatModel 工具调用", None),
    ]),
    ("mcp_mcp-overview.html", "模型上下文协议 (MCP)", [
        ("mcp_mcp-client-boot-starter-docs.html", "MCP Client Boot Starters", None),
        ("mcp_mcp-server-boot-starter-docs.html", "MCP Server Boot Starters", [
            ("mcp_mcp-stdio-sse-server-boot-starter-docs.html", "STDIO 和 SSE 服务", None),
            ("mcp_mcp-streamable-http-server-boot-starter-docs.html", "Streamable-HTTP 服务", None),
            ("mcp_mcp-stateless-server-boot-starter-docs.html", "无状态 Streamable-HTTP", None),
        ]),
        ("mcp_mcp-security.html", "MCP 安全", None),
        ("mcp_mcp-annotations-overview.html", "MCP 注解", [
            ("mcp_mcp-annotations-client.html", "客户端注解", None),
            ("mcp_mcp-annotations-server.html", "服务端注解", None),
            ("mcp_mcp-annotations-special-params.html", "特殊参数", None),
            ("mcp_mcp-annotations-examples.html", "注解示例", None),
        ]),
    ]),
    ("retrieval-augmented-generation.html", "检索增强生成 (RAG)", [
        ("etl-pipeline.html", "ETL Pipeline", None),
    ]),
    ("testing.html", "模型评估", None),
    ("vectordbs.html", "向量数据库", [
        ("vectordbs_azure.html", "Azure AI Service", None),
        ("vectordbs_azure-cosmos-db.html", "Azure Cosmos DB", None),
        ("vectordbs_bedrock-knowledge-base.html", "Bedrock Knowledge Base", None),
        ("vectordbs_apache-cassandra.html", "Apache Cassandra", None),
        ("vectordbs_chroma.html", "Chroma", None),
        ("vectordbs_couchbase.html", "Couchbase", None),
        ("vectordbs_elasticsearch.html", "Elasticsearch", None),
        ("vectordbs_gemfire.html", "GemFire", None),
        ("vectordbs_mariadb.html", "MariaDB", None),
        ("vectordbs_milvus.html", "Milvus", None),
        ("vectordbs_mongodb.html", "MongoDB Atlas", None),
        ("vectordbs_neo4j.html", "Neo4j", None),
        ("vectordbs_opensearch.html", "OpenSearch", None),
        ("vectordbs_oracle.html", "Oracle", None),
        ("vectordbs_pgvector.html", "PGvector", None),
        ("vectordbs_pinecone.html", "Pinecone", None),
        ("vectordbs_qdrant.html", "Qdrant", None),
        ("vectordbs_redis.html", "Redis", None),
        ("vectordbs_typesense.html", "Typesense", None),
        ("vectordbs_weaviate.html", "Weaviate", None),
        ("vectordbs_s3-vector-store.html", "S3 Vector Store", None),
    ]),
    ("docker-compose.html", "开发时服务", None),
    ("testcontainers.html", "Testcontainers", None),
    ("upgrade-notes.html", "升级说明", None),
]


def collect_leaves(tree):
    """Flatten tree into ordered list of (output_filename, title) for prev/next."""
    leaves = []
    for entry in tree:
        output, title, children = entry
        if output:
            leaves.append((output, title))
        if children:
            leaves.extend(collect_leaves(children))
    return leaves

FLAT_PAGES = collect_leaves(NAV_TREE)


def build_nav_html(current_output):
    """Build collapsible hierarchical navigation HTML."""
    lines = ['<ul class="nav-list">']
    _build_nav_level(NAV_TREE, current_output, lines, depth=0)
    lines.append('</ul>')
    return '\n'.join(lines)


def _build_nav_level(tree, current_output, lines, depth):
    for entry in tree:
        output, title, children = entry
        is_current = (output == current_output) if output else False
        has_kids = children is not None and len(children) > 0

        # Check if current page is in this subtree
        subtree_outputs = set()
        if children:
            subtree_outputs = _collect_outputs(children)
        is_ancestor = current_output in subtree_outputs

        classes = ['nav-item']
        if is_current:
            classes.append('is-current-page')
        if has_kids:
            classes.append('has-children')
        if is_current or is_ancestor:
            classes.append('expanded')

        indent = '  ' * depth
        lines.append(f'{indent}<li class="{" ".join(classes)}" data-depth="{depth + 2}">')

        if output:
            if has_kids:
                lines.append(f'{indent}  <a class="nav-link" href="{output}">{title}</a>')
            else:
                lines.append(f'{indent}  <a class="nav-link" href="{output}">{title}</a>')
        else:
            # Group header (no link)
            lines.append(f'{indent}  <span class="nav-text">{title}</span>')

        if has_kids:
            lines.append(f'{indent}  <ul class="nav-list">')
            _build_nav_level(children, current_output, lines, depth + 1)
            lines.append(f'{indent}  </ul>')

        lines.append(f'{indent}</li>')


def _collect_outputs(tree):
    outputs = set()
    for entry in tree:
        output, title, children = entry
        if output:
            outputs.add(output)
        if children:
            outputs.update(_collect_outputs(children))
    return outputs


def build_prev_next(current_output):
    """Build prev/next navigation buttons."""
    idx = None
    for i, (out, title) in enumerate(FLAT_PAGES):
        if out == current_output:
            idx = i
            break

    if idx is None:
        return ''

    parts = ['<nav class="pagination">']

    if idx > 0:
        prev_out, prev_title = FLAT_PAGES[idx - 1]
        parts.append(f'  <span class="prev"><a href="{prev_out}">‹ {prev_title}</a></span>')
    else:
        parts.append('  <span class="prev"></span>')

    if idx < len(FLAT_PAGES) - 1:
        next_out, next_title = FLAT_PAGES[idx + 1]
        parts.append(f'  <span class="next"><a href="{next_out}">{next_title} ›</a></span>')
    else:
        parts.append('  <span class="next"></span>')

    parts.append('</nav>')
    return '\n'.join(parts)


def fix_image_paths(html):
    html = re.sub(r'src="(?:\.\./)*(?:\.\./)_images/', 'src="img/', html)
    html = re.sub(r'src="\.\./_images/', 'src="img/', html)
    html = re.sub(r'src="_images/', 'src="img/', html)
    return html


# Map of original doc paths to our flat output filenames
_PATH_MAP = None

def _build_path_map():
    """Build mapping from original relative paths to output filenames."""
    global _PATH_MAP
    if _PATH_MAP is not None:
        return _PATH_MAP
    _PATH_MAP = {}
    for output_filename, title in FLAT_PAGES:
        # Map the output filename itself
        _PATH_MAP[output_filename] = output_filename
        # Map common original paths: chat/openai-chat.html -> chat_openai-chat.html
        original_path = output_filename.replace('_', '/')
        if original_path != output_filename:
            _PATH_MAP[original_path] = output_filename
        # Map relative names from subdirectories:
        # mcp_mcp-overview.html -> mcp-overview.html (relative from mcp/)
        if '_' in output_filename:
            parts = output_filename.split('_', 1)
            if len(parts) == 2:
                prefix, rest = parts
                # e.g., mcp_mcp-overview.html -> mcp-overview.html
                _PATH_MAP[rest] = output_filename
                # Also map mcp/mcp-overview.html
                _PATH_MAP[f'{prefix}/{rest}'] = output_filename
    return _PATH_MAP


def fix_internal_links(html, current_output):
    """Fix internal links to use our flat file structure."""
    path_map = _build_path_map()

    def replace_link(m):
        full = m.group(0)
        href = m.group(1)

        # Skip external links, anchors, assets
        if href.startswith(('http://', 'https://', '#', 'img/', 'css/', 'font/', 'mailto:')):
            return full

        # Resolve relative path - remove all ../ prefixes
        clean = href
        while clean.startswith('../'):
            clean = clean[3:]

        # Split path and anchor
        if '#' in clean:
            path_part, anchor = clean.split('#', 1)
            anchor = '#' + anchor
        else:
            path_part = clean
            anchor = ''

        # Check if this path matches any of our pages
        if path_part in path_map:
            return f'href="{path_map[path_part]}{anchor}"'

        # Try converting slashes to underscores
        flat = path_part.replace('/', '_')
        if flat in path_map:
            return f'href="{path_map[flat]}{anchor}"'

        # Not in our pages - try converting slashes to underscores anyway
        flat = path_part.replace('/', '_')
        if flat != path_part:
            return f'href="{flat}{anchor}"'
        return f'href="{path_part}{anchor}"'

    return re.sub(r'href="([^"]*)"', replace_link, html)


def strip_breadcrumbs(html):
    html = re.sub(r'<div class="breadcrumbs-container">\s*<nav[^>]*>.*?</nav>\s*</div>', '', html, flags=re.DOTALL)
    return html


def strip_pagination(html):
    """Remove original pagination nav from article HTML."""
    html = re.sub(r'<nav\s+class="pagination">.*?</nav>', '', html, flags=re.DOTALL)
    return html


def fix_div_nesting(html):
    """Fix extra closing divs by walking through and tracking depth."""
    opens = html.count('<div')
    closes = html.count('</div>')
    if closes <= opens:
        return html

    result = []
    depth = 0
    i = 0
    while i < len(html):
        if html[i:i+4] == '<div':
            depth += 1
            result.append('<div')
            i += 4
        elif html[i:i+6] == '</div>':
            if depth > 0:
                depth -= 1
                result.append('</div>')
            # else: skip excess </div>
            i += 6
        else:
            result.append(html[i])
            i += 1
    return ''.join(result)


def build_toc_from_article(article_html):
    headings = re.findall(r'<h([234])\s+id="([^"]*)"[^>]*>(.*?)</h\1>', article_html, re.DOTALL)
    if not headings:
        return '<nav><p>No headings found</p></nav>'
    items = []
    for level, anchor, text in headings:
        clean_text = re.sub(r'<[^>]+>', '', text).strip()
        import html as html_module
        clean_text = html_module.unescape(clean_text)
        items.append(f'<li class="toc-h{level}"><a href="#{anchor}">{clean_text}</a></li>')
    return '<nav><ul>\n' + '\n'.join(items) + '\n</ul></nav>'


def find_article(prefix):
    trans_file = os.path.join(TRANSLATED_DIR, f'{prefix}_article.html')
    raw_file = os.path.join(RAW_DIR, f'{prefix}_article.html')
    if os.path.exists(trans_file) and os.path.getsize(trans_file) > 100:
        return trans_file, 'translated'
    elif os.path.exists(raw_file) and os.path.getsize(raw_file) > 100:
        return raw_file, 'raw'
    return None, None


def find_toc(prefix):
    trans_file = os.path.join(TRANSLATED_DIR, f'{prefix}_toc.html')
    raw_file = os.path.join(RAW_DIR, f'{prefix}_toc.html')
    if os.path.exists(trans_file):
        return trans_file
    elif os.path.exists(raw_file):
        return raw_file
    return None


def main():
    success = 0
    skip = 0
    from_raw = 0

    for output_filename, title in FLAT_PAGES:
        # Derive prefix from output filename
        prefix = output_filename.replace('.html', '').replace('/', '_')

        article_path, source = find_article(prefix)
        if not article_path:
            print(f'  SKIP {output_filename} - no article found')
            skip += 1
            continue

        with open(article_path, 'r', encoding='utf-8') as f:
            article_html = f.read()

        article_html = fix_image_paths(article_html)
        article_html = strip_breadcrumbs(article_html)
        article_html = strip_pagination(article_html)
        article_html = fix_div_nesting(article_html)
        article_html = fix_internal_links(article_html, output_filename)

        toc_path = find_toc(prefix)
        if toc_path:
            with open(toc_path, 'r', encoding='utf-8') as f:
                toc_html = f.read()
        else:
            toc_html = build_toc_from_article(article_html)

        nav_html = build_nav_html(output_filename)
        prev_next_html = build_prev_next(output_filename)

        page = TEMPLATE.replace('{title}', title)
        page = page.replace('{nav_html}', nav_html)
        page = page.replace('{article_html}', article_html)
        page = page.replace('{toc_html}', toc_html)
        page = page.replace('{prev_next_html}', prev_next_html)

        output_path = os.path.join(DOC_DIR, output_filename)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(page)

        tag = '[EN]' if source == 'raw' else ''
        if source == 'raw':
            from_raw += 1
        print(f'  OK {output_filename} ({len(article_html)} chars) {tag}')
        success += 1

    print(f'\nDone! {success} assembled, {skip} skipped, {from_raw} from raw (English)')


if __name__ == '__main__':
    main()
