"""Cost tables for the Historical Library infrastructure options.

Every unit price sits in PRICES with the page it was read from and the date.
Every sizing figure sits in SIZE. Run: python3 cost_model.py
"""

ACCESSED = "2027-01-01"

_AWS = "https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/{}/current/us-east-1/index.json"
_S3 = _AWS.format("AmazonS3")
_ES = _AWS.format("AmazonES")
_BR = _AWS.format("AmazonBedrock")
_BRFM = _AWS.format("AmazonBedrockFoundationModels")
_RDS = _AWS.format("AmazonRDS")
_BRPAGE = "https://aws.amazon.com/bedrock/pricing/"
_RENDER = "https://render.com/pricing"
_R2 = "https://developers.cloudflare.com/r2/pricing/"
_WAI = "https://developers.cloudflare.com/workers-ai/platform/pricing/"
_VEC = "https://developers.cloudflare.com/vectorize/platform/pricing/"
_D1 = "https://developers.cloudflare.com/d1/platform/pricing/"
_VOY = "https://docs.voyageai.com/docs/pricing"
_ANT = "https://platform.claude.com/docs/en/about-claude/pricing"

PRICES = {
    "s3_gb_mo": (0.023, _S3),
    "s3_deep_archive_gb_mo": (0.00099, _AWS.format("AmazonS3GlacierDeepArchive")),
    "s3v_storage_gb_mo": (0.06, _S3),
    "s3v_put_gb": (0.20, _S3),
    "s3v_query_each": (2.5e-6, "https://aws.amazon.com/s3/pricing/"),
    "s3v_proc_gb_first100k": (3.906e-6, _S3),
    "s3v_proc_gb_100k_10m": (1.953e-6, _S3),
    "s3v_proc_gb_over10m": (0.391e-6, _S3),
    "mkb_raw_gb_mo": (5.00, _BRPAGE),
    "mkb_retrieve_each": (1.00 / 1000, _BRPAGE),
    "oss_ocu_hour": (0.24, _ES),
    "oss_storage_gb_mo": (0.024, _ES),
    "os_t3_medium_hour": (0.073, _ES),
    "os_r7g_large_hour": (0.178, _ES),
    "os_gp3_gb_mo": (0.122, _ES),
    "rds_t4g_medium_hour": (0.065, _RDS),
    "rds_t4g_large_hour": (0.129, _RDS),
    "rds_gp3_gb_mo": (0.115, _RDS),
    "aurora_acu_hour": (0.12, _RDS),
    "render_web_standard_mo": (25.0, _RENDER),
    "render_web_pro_mo": (85.0, _RENDER),
    "render_disk_gb_mo": (0.25, _RENDER),
    "render_pg_1c4g_mo": (55.0, _RENDER),
    "render_pg_2c8g_mo": (100.0, _RENDER),
    "render_pg_2c16g_mo": (160.0, _RENDER),
    "render_pg_4c32g_mo": (350.0, _RENDER),
    "render_pg_8c64g_mo": (750.0, _RENDER),
    "render_pg_gb_mo": (0.30, _RENDER),
    "neon_cu_hour": (0.106, "https://neon.com/pricing"),
    "neon_gb_mo": (0.35, "https://neon.com/pricing"),
    "supabase_pro_mo": (25.0, "https://supabase.com/pricing"),
    "supabase_large_mo": (110.0, "https://supabase.com/pricing"),
    "supabase_credit_mo": (10.0, "https://supabase.com/pricing"),
    "supabase_disk_gb_mo": (0.125, "https://supabase.com/pricing"),
    "r2_gb_mo": (0.0185, _R2),
    "b2_gb_mo": (0.00695, "https://www.backblaze.com/cloud-storage/pricing"),
    "vectorize_queried_dim": (0.01 / 1e6, _VEC),
    "vectorize_stored_dim": (0.05 / 1e8, _VEC),
    "d1_gb_mo": (0.75, _D1),
    "cf_workers_paid_mo": (5.0, "https://developers.cloudflare.com/workers/platform/pricing/"),
    "cfais_ingest_mtok": (0.75, "https://developers.cloudflare.com/ai-search/platform/limits-pricing/"),
    "cfais_gb_mo": (2.00, "https://developers.cloudflare.com/ai-search/platform/limits-pricing/"),
    "cfais_query_each": (0.75 / 1000, "https://developers.cloudflare.com/ai-search/platform/limits-pricing/"),
    "tpuf_min_mo": (16.0, "https://turbopuffer.com/pricing"),
    "tpuf_gb_mo_max": (0.33, "https://turbopuffer.com/pricing"),
    "weaviate_flex_min_mo": (45.0, "https://weaviate.io/pricing"),
    "hetzner_cpx32_eur_mo": (30.49, "https://www.hetzner.com/cloud/regular-performance/"),
    "hetzner_cpx42_eur_mo": (59.49, "https://www.hetzner.com/cloud/regular-performance/"),
    "meili_start_mo": (20.0, "https://www.meilisearch.com/pricing"),
    "emb_titan_v2_mtok": (0.02, _BR),
    "emb_titan_v2_batch_mtok": (0.01, _BR),
    "emb_cohere_v3_mtok": (0.10, _BRFM),
    "emb_cohere_v4_mtok": (0.12, _BRFM),
    "emb_voyage4_lite_mtok": (0.02, _VOY),
    "emb_voyage4_mtok": (0.06, _VOY),
    "emb_voyage4_large_mtok": (0.12, _VOY),
    "emb_openai_small_mtok": (0.02, "https://developers.openai.com/api/docs/pricing"),
    "emb_openai_large_mtok": (0.13, "https://developers.openai.com/api/docs/pricing"),
    "emb_gemini001_mtok": (0.15, "https://ai.google.dev/gemini-api/docs/pricing.md.txt"),
    "emb_gemini001_batch_mtok": (0.075, "https://ai.google.dev/gemini-api/docs/pricing.md.txt"),
    "emb_cf_bgem3_mtok": (0.012, _WAI),
    "emb_cf_qwen06_mtok": (0.012, _WAI),
    "emb_cf_gemma2_mtok": (0.0017, _WAI),
    "emb_deepinfra_bgem3_mtok": (0.01, "https://deepinfra.com/pricing"),
    "gpu_modal_l4_sec": (0.000206, "https://modal.com/pricing"),
    "gpu_runpod_4090_hour": (0.89, "https://www.runpod.io/pricing"),
    "rr_amazon_each": (1.00 / 1000, "https://aws.amazon.com/blogs/machine-learning/migrate-to-amazon-bedrock-managed-knowledge-base-with-your-coding-agent/"),
    "rr_cohere35_each": (2.00 / 1000, _BRPAGE),
    "rr_voyage3_lite_mtok": (0.02, _VOY),
    "rr_cf_bge_mtok": (0.003, _WAI),
    "haiku55_in_mtok": (0.10, _ANT),
    "haiku55_out_mtok": (0.50, _ANT),
    "sonnet56_in_mtok": (2.00, _ANT),
    "sonnet56_out_mtok": (10.00, _ANT),
    "haiku45_in_mtok": (1.00, _ANT),
    "haiku45_out_mtok": (5.00, _ANT),
}


def p(key):
    return PRICES[key][0]


# Measured on cic/texts (bytes, characters, words, file count).
SIZE = {
    "files": 3382,
    "bytes": 4_229_174_960,
    "chars": 3_997_908_036,
    "words": 606_889_457,
    "passages": 3_590_000,  # 200-word windows, 170-word step, measured on 400 MB
    "embed_mtok": 1_350,    # 1.14bn tokens (3.50 chars/token) x 1.18 overlap
    "embed_mtok_high": 1_860,  # 1.58bn tokens (2.52 chars/token) x 1.18 overlap
}

# Assumptions (not measured).
A = {
    "text_bytes_per_passage": 1_390,
    "meta_bytes_per_passage": 340,
    "interp_in": 1500, "interp_out": 300,
    "judge_in": 12000, "judge_out": 600,
    "rerank_tokens_per_query": 15_000,  # 50 passages of about 300 tokens
    "oss_awake_ocu": 1.0,
    "eur_usd": 1.15,
    "sqlite_db_gb": 10.0,  # FTS5 with text, measured 2.02 x source text on 400 MB
}

VOL = (1_000, 10_000, 100_000)
HOURS = 730


def gb(x):
    return x / 1e9


def vector_gb(n, dims, kind):
    per = {"float32": dims * 4, "int8": dims, "binary": dims / 8}[kind]
    return gb(n * per)


def money(x):
    return f"${x:,.0f}" if x >= 100 else f"${x:,.2f}"


def table(title, head, rows):
    print(f"\n## {title}\n")
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(str(c) for c in r) + " |")


# ---- monthly infrastructure by option; scale = collection multiple, q = queries/month

def s3v(scale, q, dims=1024, share=1.0):
    n = SIZE["passages"] * scale * share
    per = dims * 4 + A["text_bytes_per_passage"] + A["meta_bytes_per_passage"]
    store = gb(n * per) * p("s3v_storage_gb_mo")
    proc_gb = gb(n * (dims * 4 + 140))
    first = min(proc_gb, proc_gb * 1e5 / n)
    mid = min(proc_gb - first, proc_gb * (1e7 - 1e5) / n)
    rest = proc_gb - first - mid
    each = (p("s3v_query_each") + first * p("s3v_proc_gb_first100k")
            + mid * p("s3v_proc_gb_100k_10m") + rest * p("s3v_proc_gb_over10m"))
    originals = 4.23 * scale * p("s3_gb_mo")
    return store + originals + q * each


def sqlite_render(scale, q, pro=False):
    base = p("render_web_pro_mo" if (pro or scale >= 5) else "render_web_standard_mo")
    disk = 3 * A["sqlite_db_gb"] * scale * p("render_disk_gb_mo")  # live, new build, spare
    return base + disk + 4.23 * scale * p("r2_gb_mo")


def managed_kb(scale, q):
    return 4.16 * scale * p("mkb_raw_gb_mo") + q * p("mkb_retrieve_each") + 4.23 * scale * p("s3_gb_mo")


def render_pg(scale, q):
    plan = {1: "render_pg_1c4g_mo", 2: "render_pg_2c8g_mo", 5: "render_pg_2c16g_mo"}[scale]
    return p(plan) + 25 * scale * p("render_pg_gb_mo")


def render_pg_halfvec(scale, q):
    plan = {1: "render_pg_2c16g_mo", 2: "render_pg_4c32g_mo", 5: "render_pg_8c64g_mo"}[scale]
    return p(plan) + 25 * scale * p("render_pg_gb_mo")


def rds(scale, q):
    hour = p("rds_t4g_medium_hour" if scale == 1 else "rds_t4g_large_hour")
    return HOURS * hour + 30 * scale * p("rds_gp3_gb_mo")


def vectorize_d1(scale, q, dims=1024):
    n = SIZE["passages"] * scale
    vec = (max(0, (n + q) * dims - 50e6) * p("vectorize_queried_dim")
           + max(0, n * dims - 10e6) * p("vectorize_stored_dim"))
    d1 = max(0, 8.5 * scale - 5) * p("d1_gb_mo")
    return vec + d1 + p("cf_workers_paid_mo") + 4.23 * scale * p("r2_gb_mo")


def cf_ai_search(scale, q):
    return 4.16 * scale * p("cfais_gb_mo") + q * p("cfais_query_each")


def oss_nextgen(scale, q, ocu=None):
    ocu = A["oss_awake_ocu"] if ocu is None else ocu
    # Each isolated query keeps search awake 10 minutes; capped at a full month.
    worst_hours = min(HOURS, q * 10 / 60)
    return worst_hours * ocu * p("oss_ocu_hour") + 18 * scale * p("oss_storage_gb_mo")


def oss_classic(scale, q):
    return 2 * HOURS * p("oss_ocu_hour") + 18 * scale * p("oss_storage_gb_mo")


def os_domain(scale, q):
    hour = p("os_t3_medium_hour" if scale == 1 else "os_r7g_large_hour")
    return HOURS * hour + 40 * scale * p("os_gp3_gb_mo")


def tpuf(scale, q):
    n = SIZE["passages"] * scale
    stored = gb(n * (1024 * 4 + 1730)) * p("tpuf_gb_mo_max")
    return max(p("tpuf_min_mo"), stored)


def hetzner(scale, q):
    key = "hetzner_cpx32_eur_mo" if scale == 1 else "hetzner_cpx42_eur_mo"
    return p(key) * A["eur_usd"] + 4.23 * scale * p("r2_gb_mo")


OPTIONS = [
    ("S3 Vectors hybrid (BM25 + vector)", s3v),
    ("turbopuffer Launch", tpuf),
    ("Bedrock Managed Knowledge Base", managed_kb),
    ("SQLite file on its own Render service", sqlite_render),
    ("Own VPS (Hetzner CPX)", hetzner),
    ("Cloudflare Vectorize + D1", vectorize_d1),
    ("Cloudflare AI Search", cf_ai_search),
    ("Render Postgres + pgvector, binary index", render_pg),
    ("Render Postgres + pgvector, half-precision index", render_pg_halfvec),
    ("AWS RDS Postgres + pgvector", rds),
    ("OpenSearch Service single node", os_domain),
    ("OpenSearch Serverless NextGen (worst case)", oss_nextgen),
    ("OpenSearch Serverless Classic", oss_classic),
]


# ---- per 1,000 queries add-ons

def llm(model, i, o):
    return 1000 * (i * p(model + "_in_mtok") + o * p(model + "_out_mtok")) / 1e6


ADDONS = {
    "Interpret the question, Haiku 5.5": llm("haiku55", A["interp_in"], A["interp_out"]),
    "Interpret the question, Haiku 4.5": llm("haiku45", A["interp_in"], A["interp_out"]),
    "Interpret the question, Sonnet 5.6": llm("sonnet56", A["interp_in"], A["interp_out"]),
    "Rerank, Cloudflare bge-reranker-base": A["rerank_tokens_per_query"] * p("rr_cf_bge_mtok") / 1e3,
    "Rerank, Voyage rerank-3-lite": A["rerank_tokens_per_query"] * p("rr_voyage3_lite_mtok") / 1e3,
    "Rerank, Amazon Rerank": 1000 * p("rr_amazon_each"),
    "Rerank, Cohere 3.5 on Bedrock": 1000 * p("rr_cohere35_each"),
    "LLM judges 30 passages, Haiku 5.5": llm("haiku55", A["judge_in"], A["judge_out"]),
    "LLM judges 30 passages, Sonnet 5.6": llm("sonnet56", A["judge_in"], A["judge_out"]),
}


def main():
    n = SIZE["passages"]
    table("Collection", ["measure", "value"], [
        ["files", f"{SIZE['files']:,}"], ["bytes", f"{SIZE['bytes']:,}"],
        ["characters", f"{SIZE['chars']:,}"], ["words", f"{SIZE['words']:,}"],
        ["passages", f"{n:,}"],
        ["tokens to embed, base / high (millions)", f"{SIZE['embed_mtok']:,} / {SIZE['embed_mtok_high']:,}"]])

    rows = []
    for d in (256, 512, 1024):
        for k in ("float32", "int8", "binary"):
            rows.append([d, k] + [f"{vector_gb(n * s, d, k):.2f}" for s in (1, 2, 5)])
    table("Raw vector storage, GB (before any search index)",
          ["dimensions", "number type", "1x", "2x", "5x"], rows)

    rows = []
    for name, key in [(k, k) for k in PRICES if k.startswith("emb_")]:
        rows.append([name[4:].replace("_mtok", ""), money(p(key) * SIZE["embed_mtok"]),
                     money(p(key) * SIZE["embed_mtok_high"]),
                     money(p(key) * SIZE["embed_mtok"] * 5)])
    table("One-time cost to embed everything (also the cost of each re-embedding)",
          ["model", "1x base", "1x high", "5x base"], rows)

    rows = []
    for rate in (2_000, 20_000):
        hrs = SIZE["embed_mtok"] * 1e6 / rate / 3600
        rows.append([f"{rate:,} tokens/s", f"{hrs:.0f}",
                     money(hrs * 3600 * p("gpu_modal_l4_sec")), money(hrs * p("gpu_runpod_4090_hour"))])
    table("Rented GPU for an open model (throughput is an assumption, not measured)",
          ["assumed speed", "GPU hours", "Modal L4", "RunPod RTX 4090"], rows)

    rows = [[name] + [money(f(1, q)) for q in VOL] for name, f in OPTIONS]
    table("Monthly infrastructure, collection 1x, no rerank or interpretation",
          ["option", "1k queries", "10k", "100k"], rows)

    rows = [[name, money(f(1, 10_000)), money(f(2, 10_000)), money(f(5, 10_000))] for name, f in OPTIONS]
    table("Growth: monthly infrastructure at 10k queries", ["option", "1x", "2x", "5x"], rows)

    rows = [[k] + [money(v * q / 1000) for q in VOL] for k, v in ADDONS.items()]
    table("Query-time add-ons per month", ["add-on", "1k", "10k", "100k"], rows)

    i = ADDONS["Interpret the question, Haiku 5.5"]
    r = ADDONS["Rerank, Amazon Rerank"]
    rows = []
    for name, f, own_rr in [("S3 Vectors hybrid", s3v, False),
                            ("SQLite on Render", sqlite_render, False),
                            ("Managed Knowledge Base (rerank included)", managed_kb, True),
                            ("Render Postgres binary index", render_pg, False)]:
        for q in VOL:
            base = f(1, q)
            rows.append([name, f"{q:,}", money(base), money(base + i * q / 1000),
                         money(base + i * q / 1000 + (0 if own_rr else r * q / 1000))])
    table("Whole stacks (Haiku 5.5 interpretation; Amazon Rerank)",
          ["stack", "queries", "search only", "+ interpretation", "+ rerank"], rows)

    rows = []
    for label, restate, read in [("cheap model for both", "Haiku 5.5", "Haiku 5.5"),
                                 ("mid-priced restates, cheap reads", "Sonnet 5.6", "Haiku 5.5"),
                                 ("mid-priced for both", "Sonnet 5.6", "Sonnet 5.6")]:
        each = ADDONS[f"Interpret the question, {restate}"] + ADDONS[f"LLM judges 30 passages, {read}"]
        rows.append([label] + [money(sqlite_render(1, q) + each * q / 1000) for q in VOL])
    table("Recommended method on SQLite on Render, whole monthly cost", ["models", "1k", "10k", "100k"], rows)

    rows = []
    for share in (0.1, 0.25, 1.0):
        rows.append([f"{share:.0%}", money(p("emb_cohere_v4_mtok") * SIZE["embed_mtok"] * share),
                     money(s3v(1, 10_000, share=share)),
                     money(vector_gb(n * share, 1024, 'float32') * 1.0)
                     .replace("$", "") + " GB"])
    table("Effect of embedding only a priority share (all text stays searchable by words)",
          ["share embedded", "one-time, Cohere v4", "S3 Vectors monthly", "float32 vectors"], rows)

    rows = [[o, money(oss_nextgen(1, 1_000, o)), money(oss_nextgen(1, 10_000, o))] for o in (0.5, 1.0, 2.0)]
    table("OpenSearch NextGen sensitivity to capacity while awake", ["OCU awake", "1k", "10k"], rows)

    dims = n * 1024
    table("Other managed databases, 1x, monthly floor",
          ["service and assumed size", "cost"], [
              ["Neon, 1 CU (4 GB) always on + 25 GB",
               money(HOURS * p("neon_cu_hour") + 25 * p("neon_gb_mo"))],
              ["Supabase Pro + Large (8 GB) + 25 GB",
               money(p("supabase_pro_mo") + p("supabase_large_mo") - p("supabase_credit_mo")
                     + 17 * p("supabase_disk_gb_mo"))],
              ["Aurora Serverless v2, 2 ACU (4 GB) always on + 25 GB",
               money(2 * HOURS * p("aurora_acu_hour") + 25 * 0.10)],
              ["Weaviate Flex, 1024d, 25 GB (list 'from' rates)",
               money(max(p("weaviate_flex_min_mo"), dims * 0.00465 / 1e6 + 25 * 0.12))]])

    table("Preservation and backup per month", ["copy", "cost"], [
        ["originals, S3 Standard", money(4.23 * p("s3_gb_mo"))],
        ["originals, R2", money(4.23 * p("r2_gb_mo"))],
        ["originals, Backblaze B2", money(4.23 * p("b2_gb_mo"))],
        ["originals, S3 Glacier Deep Archive", money(4.23 * p("s3_deep_archive_gb_mo"))],
        ["float32 1024d vectors, S3 Standard", money(vector_gb(n, 1024, "float32") * p("s3_gb_mo"))],
        ["int8 1024d vectors, R2", money(vector_gb(n, 1024, "int8") * p("r2_gb_mo"))]])

    table("Other one-time loads", ["item", "cost"], [
        ["S3 Vectors upload, 1x", money(gb(n * (4096 + 1730)) * p("s3v_put_gb"))],
        ["Cloudflare AI Search ingestion, 1x", money(SIZE["embed_mtok"] * p("cfais_ingest_mtok"))]])

    print("\n## Price sources (all accessed " + ACCESSED + ")\n")
    for k, (v, url) in PRICES.items():
        print(f"- {k} = {v:g}  {url}")


if __name__ == "__main__":
    main()
