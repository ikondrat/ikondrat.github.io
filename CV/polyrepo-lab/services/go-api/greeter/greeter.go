// Package greeter builds greeting strings. It's the reusable business logic,
// deliberately kept separate from main() so it can be unit-tested on its own
// and reused by other targets.
package greeter

import "fmt"

// Greet returns a friendly greeting for name.
func Greet(name string) string {
	return fmt.Sprintf("Hello, %s, from the Go API!", name)
}
