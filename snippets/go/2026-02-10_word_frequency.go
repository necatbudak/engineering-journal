package main

import (
	"fmt"
	"strings"
)

func frequency(text string) map[string]int {
	counts := make(map[string]int)
	for _, word := range strings.Fields(strings.ToLower(text)) {
		word = strings.Trim(word, ".,:;")
		if word != "" {
			counts[word]++
		}
	}
	return counts
}

func main() {
	fmt.Println(frequency("session opened session revoked"))
}
// Reviewed 2026-02-10
