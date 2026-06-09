def merge_sort(data_list, key_func=lambda x: x, reverse=False):
    """Ordenação Merge Sort. Complexidade: O(n log n)."""
    if len(data_list) <= 1:
        return data_list

    mid = len(data_list) // 2
    left = merge_sort(data_list[:mid], key_func, reverse)
    right = merge_sort(data_list[mid:], key_func, reverse)

    return merge(left, right, key_func, reverse)

def merge(left, right, key_func, reverse):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        val_left = key_func(left[i])
        val_right = key_func(right[j])
        
        condition = val_left > val_right if reverse else val_left < val_right
        
        if condition:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def binary_search(data_list, target, key_func=lambda x: x):
    """Busca Binária. Assume que data_list já está ordenado pelo key_func. Complexidade O(log n)."""
    low = 0
    high = len(data_list) - 1

    while low <= high:
        mid = (low + high) // 2
        val_mid = key_func(data_list[mid])
        
        if val_mid == target:
            return data_list[mid]
        elif val_mid < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return None
