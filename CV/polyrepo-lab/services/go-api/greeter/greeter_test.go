package greeter

import "testing"

func TestGreet(t *testing.T) {
	got := Greet("Kondrat")
	want := "Hello, Kondrat, from the Go API!"
	if got != want {
		t.Errorf("Greet() = %q, want %q", got, want)
	}
}
