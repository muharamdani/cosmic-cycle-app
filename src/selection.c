#include "selection.h"

#include <string.h>

int select_same_app_window(const struct window_summary *windows,
                           size_t count,
                           bool reverse)
{
    size_t active = count;

    for (size_t i = 0; i < count; ++i) {
        if (windows[i].active && windows[i].app_id != NULL &&
            windows[i].app_id[0] != '\0') {
            active = i;
            break;
        }
    }

    if (active == count) {
        return -1;
    }

    for (size_t offset = 1; offset < count; ++offset) {
        size_t candidate = reverse
                               ? (active + count - offset) % count
                               : (active + offset) % count;

        if (windows[candidate].app_id != NULL &&
            strcmp(windows[active].app_id, windows[candidate].app_id) == 0) {
            return (int)candidate;
        }
    }

    return -1;
}
