"""Small homepage section for anonymous visitor notes."""

def letterbox():
    return '''
<section class="section tight letterbox-section" id="letterbox" aria-labelledby="letterbox-title">
  <div class="wrap">
    <div class="letterbox-card">
      <div class="letterbox-intro">
        <div class="postbox-art" aria-hidden="true">
          <span class="postbox-stand"></span>
          <span class="postbox-body"><i class="postbox-slot"></i><b class="postbox-envelope"></b></span>
          <span class="postbox-flag"></span>
        </div>
        <div>
          <p class="eyebrow">From the trail</p>
          <h2 id="letterbox-title">The adventurer’s letterbox.</h2>
          <p>Found something you liked here? Leave me a little note before you head off.</p>
        </div>
      </div>
      <form class="letterbox-form" data-letterbox method="post">
        <label for="visitor-note">Your note</label>
        <textarea id="visitor-note" name="message" rows="4" maxlength="1500" required disabled
          placeholder="A thought, a hello, or something you found along the way…"></textarea>
        <div hidden><label>Leave this field empty <input name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
        <p class="letterbox-hint" data-letterbox-idle>The letterbox is getting ready to receive notes.</p>
        <p class="letterbox-hint" data-letterbox-privacy hidden>No name or email required. Notes go privately to Yann through <a href="https://formspree.io/legal/privacy-policy/">Formspree</a>.</p>
        <button type="submit" class="btn" disabled>Post my note</button>
        <p class="letterbox-status" data-letterbox-status role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>
'''
