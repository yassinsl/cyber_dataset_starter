"""Qwen native chat template, assistant-only supervision, no silent truncation."""
def encode(row, tokenizer, max_length):
    messages = row['messages']
    kwargs = {'tools': row['tools']} if row.get('tools') else {}
    def render(ms, generation=False):
        return tokenizer.apply_chat_template(ms, tokenize=False, add_generation_prompt=generation, **kwargs)
    full = render(messages)
    spans = []
    for i, message in enumerate(messages):
        if message['role'] != 'assistant':
            continue
        before, through = render(messages[:i], True), render(messages[:i+1])
        if not full.startswith(before) or not full.startswith(through):
            raise ValueError('Chat template prefix mismatch; inspect masks before training')
        spans.append((len(before), len(through)))
    encoded = tokenizer(full, add_special_tokens=False, return_offsets_mapping=True)
    ids, offsets = encoded['input_ids'], encoded['offset_mapping']
    if len(ids) > max_length:
        raise ValueError(f"{row['id']}: {len(ids)} tokens > {max_length}; revise the example or increase context")
    labels = [token if end > start and any(start >= a and end <= b for a,b in spans) else -100
              for token, (start,end) in zip(ids, offsets)]
    if not any(x != -100 for x in labels):
        raise ValueError('No supervised tokens')
    return {'input_ids': ids, 'attention_mask': [1]*len(ids), 'labels': labels}

def collate(rows, pad_id):
    import torch
    length = max(len(r['input_ids']) for r in rows)
    return {name: torch.tensor([r[name] + [fill] * (length-len(r[name])) for r in rows], dtype=torch.long)
            for name, fill in [('input_ids', pad_id), ('attention_mask', 0), ('labels', -100)]}
