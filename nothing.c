#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *next;
};

int main() {
    struct Node *first;
    struct Node *second;    
    struct Node *third;

    first = malloc(sizeof(struct Node));
    second = malloc(sizeof(struct Node));
    third = malloc(sizeof(struct Node));

    if (first == NULL || second == NULL || third == NULL) {
        printf("Memory allocation failed");
        return 1;
    }

    first->data = 2018;
    first->next = second;

    second->data = 3027;
    second->next = third;

    third->data = 4036;
    third->next = NULL;

    printf("%d\n", first->data);
    printf("%d\n", second->data);
    printf("%d\n", third->data);

    struct Node *head = first;

    free(head);
    free(first);
    free(second);
    free(third);
    return 0;
}