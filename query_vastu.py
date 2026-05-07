from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer, CrossEncoder
from qdrant_client.models import Filter, FieldCondition, MatchValue
import redis

# =========================
# 🔥 REDIS
# =========================
#redis_client = redis.Redis(host='localhost', port=6379, db=0)

# =========================
# ✅ MODELS
# =========================
model = SentenceTransformer('all-MiniLM-L6-v2')
cross_encoder = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

client = QdrantClient(path="qdrant_data")
collection_name = "vastu_rules"

# =========================
# 🧠 MEMORY
# =========================
memory = []

def store_memory(user_query, results):
    memory.append({
        "query": user_query,
        "results": results
    })

def build_memory_context():
    context = ""
    for m in memory[-3:]:
        context += m["query"] + " "
    return context

# =========================
# ⚡ CACHE
# =========================
def get_cached_answer(query):
    #cached = redis_client.get(query)
   # if cached:
        #return cached.decode()
    return None

def store_cache(query, answer):
   # redis_client.set(query, answer)
   pass

# =========================
# 🔥 KEYWORD + PRIORITY RERANK
# =========================
def keyword_priority_rerank(results, query):
    query_words = query.lower().split()

    priority_map = {
        "Critical": 3,
        "High": 2,
        "Medium": 1,
        "Low": 0
    }

    for r in results:
        text = r["text"].lower()

        keyword_score = sum(1 for w in query_words if w in text)
        priority_score = priority_map.get(r.get("priority", "Low"), 0)

        r["score"] = keyword_score + priority_score

    return sorted(results, key=lambda x: x["score"], reverse=True)

# =========================
# 🔥 CROSS ENCODER RERANK
# =========================
def cross_encoder_rerank(results, query):
    pairs = [(query, r["text"]) for r in results]
    scores = cross_encoder.predict(pairs)

    for i, r in enumerate(results):
        r["ce_score"] = scores[i]

    return sorted(results, key=lambda x: x["ce_score"], reverse=True)

# =========================
# 🔍 SEARCH
# =========================
def search_rules(query, room=None, direction=None, category=None, priority=None):

    # Memory context
    memory_context = build_memory_context()
    if memory_context:
        query = memory_context + query

    query_vector = model.encode(query).tolist()

    conditions = []

    if room:
        conditions.append(FieldCondition(key="room", match=MatchValue(value=room)))

    if direction:
        conditions.append(FieldCondition(key="direction", match=MatchValue(value=direction)))

    if category:
        conditions.append(FieldCondition(key="category", match=MatchValue(value=category)))

    if priority:
        conditions.append(FieldCondition(key="priority", match=MatchValue(value=priority)))

    # Try Critical first
    high_priority_filter = Filter(
        must=conditions + [
            FieldCondition(key="priority", match=MatchValue(value="Critical"))
        ]
    )

    search_result = client.query_points(
        collection_name=collection_name,
        query=query_vector,
        limit=10,
        query_filter=high_priority_filter
    )

    results = [r.payload for r in search_result.points]

    # Fallback
    if not results:
        filter_obj = Filter(must=conditions) if conditions else None

        search_result = client.query_points(
            collection_name=collection_name,
            query=query_vector,
            limit=10,
            query_filter=filter_obj
        )

        results = [r.payload for r in search_result.points]

    return results

# =========================
# 🧠 CONTEXT
# =========================
def build_context(results):
    context = ""
    for r in results:
        context += f"- {r['text']}\n"
    return context

# =========================
# 🤖 ANSWER
# =========================
def generate_answer(query, context):
    lines = [l.replace("- ", "") for l in context.strip().split("\n") if l]

    if not lines:
        return "No Vastu guidance found."

    answer = f"According to Vastu principles, {lines[0]}\n\n"

    if len(lines) > 1:
        answer += "\nKey recommendations:\n"
        for l in lines[1:]:
            answer += f"- {l}\n"

    return answer

# =========================
# 🧪 MAIN
# =========================
if __name__ == "__main__":

    query = "kitchen vastu rules"

    cached = get_cached_answer(query)

    if cached:
        print("⚡ From Cache:\n", cached)

    else:
        print("🤖 Generating...\n")

        results = search_rules(query=query, room="Kitchen")

        store_memory(query, results)

        # 🔥 STEP 1: Keyword + Priority
        results = keyword_priority_rerank(results, query)

        # 🔥 STEP 2: Limit for speed
        results = results[:10]

        # 🔥 STEP 3: Cross Encoder
        results = cross_encoder_rerank(results, query)
        results = results[:3]

        context = build_context(results)

        final_answer = generate_answer(query, context)

        store_cache(query, final_answer)

        print("\n🤖 Answer:\n", final_answer)

    client.close()