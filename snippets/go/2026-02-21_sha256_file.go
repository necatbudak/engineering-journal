package main

import (
	"crypto/sha256"
	"fmt"
	"io"
	"os"
)

func fileHash(path string) (string, error) {
	f, err := os.Open(path)
	if err != nil {
		return "", err
	}
	defer f.Close()
	h := sha256.New()
	if _, err := io.Copy(h, f); err != nil {
		return "", err
	}
	return fmt.Sprintf("%x", h.Sum(nil)), nil
}

func main() {
	sum, err := fileHash("README.md")
	if err != nil {
		fmt.Println("error:", err)
		return
	}
	fmt.Println(sum)
}
// Reviewed 2026-02-21
