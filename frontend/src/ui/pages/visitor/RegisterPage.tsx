"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useRef, useState } from "react";
import { motion } from "framer-motion";
import { Loader2 } from "lucide-react";

import SplitPage from "@/ui/components/authpage/SplitPage";
import AuthHero from "@/ui/components/authpage/AuthHero";
import PrimaryButton from "@/ui/components/basic/PrimaryButton";
import TermsModal from "@/ui/components/authpage/TermsModal";

export default function RegisterPage() {
  const router = useRouter();
  const [showTerms, setShowTerms] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [acceptError, setAcceptError] = useState("");
  const acceptRef = useRef<HTMLInputElement>(null);

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    setAcceptError("");

    const accepted = !!acceptRef.current?.checked;
    if (!accepted) {
      setAcceptError("Please accept terms");
      return;
    }

    setSubmitting(true);

    // Redirect normal users to Authentik OIDC login/signup flow
    window.location.href = "/api/auth/login/";
  };

  return (
    <div className="relative">
      <SplitPage
        heroPosition="right"
        heroSide={<AuthHero side="left" />}
        formSide={
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5 }}
          >
            <p className="text-3xl font-extrabold mb-3">
              <span className="text-pine">Game on!</span>{" "}
              <span className="text-walnut">Create an Account!</span>
            </p>

            <p className="mb-6 text-sm text-walnut">
              New player accounts are now created through our secure sign-in system.
              Continue to Authentik to sign up or sign in.
            </p>

            <form onSubmit={handleSubmit} className="space-y-2">
              <label className="mt-5 flex items-center gap-2 text-sm text-onyx">
                <input
                  ref={acceptRef}
                  type="checkbox"
                  name="accept"
                  className="h-4 w-4 rounded border-platinum text-white focus:ring-sea accent-pine"
                />
                <span>
                  I agree to the{" "}
                  <button
                    type="button"
                    onClick={() => setShowTerms(true)}
                    className="font-semibold text-sea underline underline-offset-2"
                  >
                    Terms & Conditions
                  </button>
                </span>
              </label>

              {acceptError && (
                <span className="text-xs text-red-600">{acceptError}</span>
              )}

              <div className="mt-6">
                <PrimaryButton
                  type="submit"
                  disabled={submitting}
                  className="flex w-full items-center justify-center gap-2 text-white transition-all duration-300 hover:scale-[1.02]"
                >
                  {submitting ? (
                    <>
                      <Loader2 size={18} className="animate-spin" /> Redirecting…
                    </>
                  ) : (
                    "Continue to Sign Up"
                  )}
                </PrimaryButton>
              </div>

              <p className="pt-2 text-center text-sm text-walnut">
                Already have an account?{" "}
                <Link href="/login" className="font-semibold text-sea underline">
                  Sign In
                </Link>
              </p>
            </form>

            <TermsModal
              open={showTerms}
              onClose={() => setShowTerms(false)}
              onAccept={() => {
                if (acceptRef.current) acceptRef.current.checked = true;
                setAcceptError("");
              }}
            />
          </motion.div>
        }
      />
    </div>
  );
}